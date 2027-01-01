#!/usr/bin/env python3
"""Design Queue: keeps a project's design options in order and builds the pages that show them.

Everything for a project lives in <project>/design-queue/:
  queue.json                     the list of designs and their status
  <design-id>/queue-item.json    what the design is, its options and the recommendation
  <design-id>/option-A.html ...  the clickable options
  index.html, items.json         built by this script, never edited by hand
What is shared between projects (their names, and the online page's address) lives in ~/.design-queue/.

Run `dq.py --help` for the commands. Python 3.8 or newer, no packages needed.
"""
import argparse
import hashlib
import html
import http.client
import http.server
import io
import json
import os
import pathlib
import re
import sys
import tempfile
import unicodedata
import urllib.parse
import urllib.request
import webbrowser

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / 'templates'
SAMPLE = ROOT / 'sample'
FOLDER = 'design-queue'
DONE = '_done'
HOME_DIR = '_home'
ID = re.compile(r'[a-z0-9]+(-[a-z0-9]+)*\Z')
COLOR = re.compile(r'#[0-9a-fA-F]{6}\Z')
OPTION = re.compile(r'[A-D]\Z')
COLORS = ['#1554C0', '#B4441A', '#0F766E', '#8A2BA8', '#A3123A', '#3F6212', '#374151', '#9A5B00']
WAITING, REDO, TEST = '', 'redo', 'todo'
STATUS_WORDS = {'waiting': WAITING, 'redo': REDO, 'test': TEST}
SRC = 'option-{o}.html?view={view}&theme={theme}&state={state}'
MAX_FILES = 255
PUBLIC = {'.html', '.css', '.js', '.json', '.svg', '.png', '.jpg', '.jpeg', '.webp', '.gif', '.avif', '.ico',
          '.woff', '.woff2', '.ttf', '.otf', '.mp4', '.webm', '.mp3'}        # the only kinds of file that are ever shown or uploaded
LOGOS = ('.svg', '.png', '.jpg', '.webp')
SAMPLE_ID = 'sample-coffee'
DEFAULT_PORT = 8717
MARK = 'X-Design-Queue'             # says which settings folder a running page belongs to


class Problem(Exception):
    """Something the person or Claude can fix; shown as one line."""


# ---------- small helpers ----------

def read_json(path, default=None):
    if not path.exists():
        if default is not None:
            return default
        raise Problem(f'{path} is missing')
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except ValueError as e:
        raise Problem(f'{path} is not valid JSON: {e}') from e


def write_text(path, text):
    """All or nothing, so a reader never sees half a file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temp = tempfile.mkstemp(prefix='.dq-', dir=str(path.parent))
    try:
        with os.fdopen(handle, 'w', encoding='utf-8') as file:
            file.write(text)
        os.chmod(temp, 0o644)
        os.replace(temp, path)
    except OSError:
        os.unlink(temp)
        raise


def to_json(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + '\n'


def write_json(path, data):
    write_text(path, to_json(data))


def check_id(value, what='id'):
    if not ID.match(value or ''):
        raise Problem(f'{what} "{value}" must be lowercase letters, numbers and single hyphens, like "settings-page"')
    return value


def slugify(text):
    plain = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', plain.lower()).strip('-') or 'project'


def script_json(data):
    """JSON that is safe inside a <script> block."""
    return json.dumps(data, ensure_ascii=False).replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')


# ---------- shared settings ----------

def shared_dir():
    return pathlib.Path(os.environ.get('DESIGN_QUEUE_HOME') or pathlib.Path.home() / '.design-queue')


def load_config():
    config = read_json(shared_dir() / 'config.json', {})
    return {'mode': '', 'lang': 'en', 'artifact': {}, 'projects': [], **config}


def save_config(config):
    write_json(shared_dir() / 'config.json', config)


def with_project(config, project):
    """The same settings with this project added, or replaced in place."""
    known = [p['id'] for p in config['projects']]
    if project['id'] in known:
        projects = [project if p['id'] == project['id'] else p for p in config['projects']]
    else:
        projects = [*config['projects'], project]
    return {**config, 'projects': projects}


# ---------- a project's queue ----------

def find_queue(start=None):
    here = pathlib.Path(start or os.getcwd()).resolve()
    for folder in [here, *here.parents]:
        if (folder / FOLDER / 'queue.json').exists():
            return folder / FOLDER
    raise Problem('This project has no design queue yet. Run: dq.py init --name "Project name"')


def logo_of(folder):
    return next((f'logo{s}' for s in LOGOS if (folder / f'logo{s}').is_file()), '')


def register(folder, config):
    """Keep the shared list right even after the project was cloned, moved or opened on a new computer."""
    queue = load_queue(folder)
    old = next((p for p in config['projects'] if p['id'] == queue['id']), {})
    color = queue.get('color') or old.get('color') or COLORS[0]
    new = {'id': queue['id'], 'name': queue['name'], 'color': color if COLOR.match(color) else COLORS[0], 'logo': logo_of(folder), 'path': str(folder)}
    if new == old:
        return config
    save_config(with_project(config, new))
    return with_project(config, new)


def load_queue(folder):
    queue = read_json(folder / 'queue.json')
    check_id(queue.get('id'), 'project id')
    return {'items': [], **queue}


def entry_of(queue, design):
    for entry in queue['items']:
        if entry['id'] == design:
            return entry
    known = ', '.join(e['id'] for e in queue['items']) or 'none yet'
    raise Problem(f'No design called "{design}" in the queue (there are: {known})')


def with_status(queue, design, status):
    entry_of(queue, design)
    return {**queue, 'items': [{**e, 'status': status} if e['id'] == design else e for e in queue['items']]}


def states_of(design, raw):
    if not isinstance(raw, list) or any(not isinstance(s, dict) or not s.get('key') or not s.get('label') for s in raw):
        raise Problem(f'{design}: "states" must be a list like [{{"key": "empty", "label": "Empty"}}]')
    return [[s['key'], s['label']] for s in raw]


def load_item(folder, entry):
    design = check_id(entry.get('id'), 'design id')
    data = read_json(folder / design / 'queue-item.json')
    options = data.get('options') or []
    keys = [o.get('key') for o in options]
    missing = [f for f in ('name', 'recommendation', 'why') if not data.get(f)]
    if missing:
        raise Problem(f'{design}: queue-item.json needs {", ".join(missing)}')
    if not 2 <= len(options) <= 4 or len(set(keys)) != len(keys) or any(not OPTION.match(str(k)) for k in keys):
        raise Problem(f'{design}: give 2 to 4 options with the keys A, B, C, D (three is best)')
    if any(not o.get('title') or not o.get('line') for o in options):
        raise Problem(f'{design}: every option needs a title and one line that says what it is')
    if data['recommendation'] not in keys:
        raise Problem(f'{design}: recommendation "{data["recommendation"]}" is not one of {", ".join(keys)}')
    if data.get('device', 'desk') not in ('desk', 'phone'):
        raise Problem(f'{design}: device must be "desk" or "phone"')
    for key in keys:
        if not (folder / design / f'option-{key}.html').is_file():
            raise Problem(f'{design}: option-{key}.html is missing')
    states = states_of(design, data.get('states', []))
    if data.get('first') and data['first'] not in [s[0] for s in states]:
        raise Problem(f'{design}: first "{data["first"]}" is not one of its states')
    return {
        'id': design, 'name': data['name'], 'status': entry.get('status', WAITING), 'rec': data['recommendation'],
        'why': data['why'], 'said': data.get('youSaid', ''), 'device': data.get('device', 'desk'), 'first': data.get('first', ''),
        'opts': [{'key': o['key'], 'title': o['title'], 'line': o['line']} for o in options],
        'src': f'{design}/{SRC}', 'states': states,
    }


def warnings_for(folder, item):
    """Things that would leave an option blank or broken once it is online."""
    found = []
    shared = ''.join(f.read_text(encoding='utf-8', errors='replace') for f in sorted((folder / item['id']).rglob('*.js')))
    for o in item['opts']:
        name = f'{item["id"]}/option-{o["key"]}.html'
        text = (folder / name).read_text(encoding='utf-8', errors='replace')
        if 'theme' not in text + shared:
            found.append(f'{name}: never reads ?theme=, so the Light/Dark switch will do nothing')
        if item['states'] and 'state' not in text + shared:
            found.append(f'{name}: never reads ?state=, so the Try row will do nothing')
        if re.search(r'<(?:img|video|audio|source)\b[^>]*\bsrc=["\']https?://', text, re.I):
            found.append(f'{name}: loads a picture or video from another site; save it in the folder instead')
        if re.search(r'(?:src|href)=["\'](?:/(?!/)|file:|[A-Za-z]:\\)', text):
            found.append(f'{name}: uses an absolute path; use a path inside its own folder')
    return found


def fill(name, values):
    page = (TEMPLATES / name).read_text(encoding='utf-8')
    return re.sub(r'\{\{([A-Z]+)\}\}', lambda m: values[m.group(1)], page)


def build(folder, config):
    queue = load_queue(folder)
    items = [load_item(folder, e) for e in queue['items']]
    lang = config['lang']
    page = fill('queue.html', {'LANG': lang, 'APP': html.escape(queue['name']), 'ITEMS': script_json(items),
                               'WORDS': (TEMPLATES / f'words-{lang}.json').read_text(encoding='utf-8')})
    write_text(folder / 'index.html', page)
    write_json(folder / 'items.json', items)
    return queue, items


def home_pages(config):
    """The home page and the list of projects it reads, as text."""
    lang = config['lang']
    shown = [{k: p[k] for k in ('id', 'name', 'color', 'logo')} for p in config['projects']]
    words = (TEMPLATES / f'words-{lang}.json').read_text(encoding='utf-8')
    return {'index.html': fill('home.html', {'LANG': lang, 'WORDS': words}), 'projects.json': to_json(shown)}


def build_home(config, into):
    for name, text in home_pages(config).items():
        write_text(into / name, text)


def rebuild(folder):
    config = register(folder, load_config())
    queue, items = build(folder, config)
    build_home(config, folder / HOME_DIR)
    waiting = sum(i['status'] == WAITING for i in items)
    print(f'{queue["name"]}: {len(items)} in the queue, {waiting} waiting for a pick')
    for line in [w for i in items for w in warnings_for(folder, i)]:
        print('Check: ' + line)


# ---------- commands ----------

def cmd_init(args):
    folder = pathlib.Path.cwd() / FOLDER
    if (folder / 'queue.json').exists():
        raise Problem(f'This project already has a design queue: {folder}')
    config = load_config()
    project = check_id(args.id or slugify(args.name), 'project id')
    if project in (HOME_DIR, DONE) or any(p['id'] == project and p.get('path') != str(folder) for p in config['projects']):
        raise Problem(f'Another project already uses the id "{project}". Pick one with --id')
    color = args.color or COLORS[len(config['projects']) % len(COLORS)]
    if not COLOR.match(color):
        raise Problem('color must look like #1554C0')
    write_json(folder / 'queue.json', {'id': project, 'name': args.name, 'color': color, 'items': []})
    (folder / '.gitignore').write_text(f'{HOME_DIR}/\nindex.html\nitems.json\n', encoding='utf-8')
    rebuild(folder)
    print(f'Made {folder}')


def cmd_settings(args):
    config = load_config()
    changes = {k: v for k, v in (('mode', args.mode), ('lang', args.lang)) if v}
    if changes:
        config = {**config, **changes}
        save_config(config)
    if args.lang:
        for folder in [pathlib.Path(p['path']) for p in config['projects'] if p.get('path')]:
            if (folder / 'queue.json').exists():
                build(folder, config)
                build_home(config, folder / HOME_DIR)
    print(json.dumps({k: config[k] for k in ('mode', 'lang', 'artifact')}, ensure_ascii=False))


def cmd_project(args):
    """Change how this project looks on the home page, or list one that lives on another computer."""
    if args.color and not COLOR.match(args.color):
        raise Problem('color must look like #1554C0')
    changes = {k: v for k, v in (('name', args.name), ('color', args.color)) if v}
    config = load_config()
    if args.id:
        check_id(args.id, 'project id')
        if args.logo or any(p['id'] == args.id and p.get('path') for p in config['projects']):
            raise Problem('That project is on this computer: run this inside its folder, without --id')
        old = next((p for p in config['projects'] if p['id'] == args.id), {'id': args.id, 'name': args.id, 'color': COLORS[0], 'logo': '', 'path': ''})
        save_config(with_project(config, {**old, **changes}))
        return
    folder = find_queue()
    if args.logo:
        source = pathlib.Path(args.logo)
        if source.suffix.lower() not in LOGOS or not source.is_file():
            raise Problem('logo must be an svg, png, jpg or webp file')
        image = source.read_bytes()
        for old_logo in [folder / f'logo{s}' for s in LOGOS]:
            if old_logo.exists():
                old_logo.unlink()
        (folder / f'logo{source.suffix.lower()}').write_bytes(image)
    write_json(folder / 'queue.json', {**load_queue(folder), **changes})
    rebuild(folder)


def cmd_add(args):
    folder = find_queue()
    queue = load_queue(folder)
    design = check_id(args.design, 'design id')
    if any(e['id'] == design for e in queue['items']):
        raise Problem(f'"{design}" is already in the queue. To show a new version, run: dq.py status {design} waiting')
    load_item(folder, {'id': design})
    write_json(folder / 'queue.json', {**queue, 'items': [*queue['items'], {'id': design, 'status': WAITING}]})
    rebuild(folder)


def cmd_build(_args):
    rebuild(find_queue())


def cmd_pick(args):
    folder = find_queue()
    queue = load_queue(folder)
    item = load_item(folder, entry_of(queue, args.design))
    option = args.option.upper()
    if option not in [o['key'] for o in item['opts']]:
        raise Problem(f'{args.design} has no option {option}')
    write_json(folder / 'queue.json', with_status(queue, args.design, f'{option}, {args.note}' if args.note else option))
    rebuild(folder)
    print(f'Build from: {folder / args.design / f"option-{option}.html"}')


def cmd_status(args):
    folder = find_queue()
    write_json(folder / 'queue.json', with_status(load_queue(folder), args.design, STATUS_WORDS[args.status]))
    rebuild(folder)


def cmd_done(args):
    """The design is live in the real app: take it off the page, keep its files."""
    folder = find_queue()
    queue = load_queue(folder)
    entry_of(queue, args.design)
    target, n = folder / DONE / args.design, 2
    while target.exists():
        target, n = folder / DONE / f'{args.design}-{n}', n + 1
    target.parent.mkdir(exist_ok=True)
    if (folder / args.design).exists():
        os.rename(folder / args.design, target)          # first, so a locked file leaves everything as it was
    write_json(folder / 'queue.json', {**queue, 'items': [e for e in queue['items'] if e['id'] != args.design]})
    rebuild(folder)
    print(f'Its files are kept in {target}')


def cmd_list(_args):
    folder = find_queue()
    queue = load_queue(folder)
    for item in [load_item(folder, e) for e in queue['items']]:
        status = {WAITING: 'waiting for a pick', REDO: 'new version coming', TEST: 'to test'}.get(item['status'], f'picked {item["status"]}')
        print(f'{item["id"]}: {item["name"]} ({status})')
    if not queue['items']:
        print('The queue is empty')


def cmd_sample(_args):
    folder = find_queue()
    queue = load_queue(folder)
    target = folder / SAMPLE_ID
    if target.exists():
        raise Problem(f'The sample is already there: {target}')
    lang = load_config()['lang']
    for file in sorted((SAMPLE / SAMPLE_ID).iterdir()):
        name = 'queue-item.json' if file.name == f'queue-item.{lang}.json' else file.name
        if name == 'queue-item.json' or not name.startswith('queue-item'):
            write_text(target / name, file.read_text(encoding='utf-8').replace('{{LANG}}', lang))
    write_json(folder / 'queue.json', {**queue, 'items': [*queue['items'], {'id': SAMPLE_ID, 'status': WAITING}]})
    rebuild(folder)


# ---------- the online page ----------

def public_files(folder):
    """What belongs on the page for one project: {served path: file}. Web files of the designs in the queue, nothing else."""
    queue = load_queue(folder)
    logo = logo_of(folder)
    found = [folder / n for n in ('index.html', 'items.json', logo) if n]
    for entry in queue['items']:
        for path in sorted((folder / check_id(entry['id'], 'design id')).rglob('*')):
            hidden = any(part.startswith('.') for part in path.relative_to(folder).parts)
            if path.is_file() and not hidden and path.suffix.lower() in PUBLIC and path.name != 'queue-item.json':
                found.append(path)
    base = folder.resolve()
    for path in found:
        if base not in path.resolve().parents:
            raise Problem(f'{path.relative_to(folder)} points outside the design queue folder; copy the real file in')
    return {f'{queue["id"]}/{path.relative_to(folder).as_posix()}': path for path in found}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pending_file(queue):
    return shared_dir() / f'pending-{queue["id"]}.json'


def cmd_upload(args):
    folder = find_queue()
    config = register(folder, load_config())
    queue, _ = build(folder, config)
    build_home(config, folder / HOME_DIR)
    home = folder / HOME_DIR / 'index.html'
    files = {'index.html': home, 'projects.json': folder / HOME_DIR / 'projects.json', **public_files(folder)}
    sent = {} if args.all else read_json(shared_dir() / 'published.json', {})
    now = {as_: digest(path) for as_, path in files.items()}
    changed = [as_ for as_ in files if sent.get(as_) != now[as_]]
    gone = [as_ for as_ in sent if as_.startswith(queue['id'] + '/') and as_ not in files]
    write_json(pending_file(queue), {'files': now, 'gone': gone})
    print(json.dumps({'artifact': config['artifact'], 'title': 'Design queue', 'home': str(home.resolve()),
                      'files': [{'as': a, 'path': str(files[a].resolve())} for a in changed], 'remove': gone}, ensure_ascii=False, indent=1))
    if len(changed) > MAX_FILES:
        print(f'{len(changed)} files: send them in groups of {MAX_FILES} or fewer', file=sys.stderr)


def cmd_published(args):
    """Remember what is online now, so the next upload sends only what changed."""
    pending = read_json(pending_file(load_queue(find_queue())))
    config = load_config()
    old = config['artifact']
    given = {k: v for k, v in (('slug', args.slug), ('url', args.url)) if v}
    new_page = any(old.get(k) and old[k] != v for k, v in given.items())       # a different page starts empty
    before = {} if new_page else read_json(shared_dir() / 'published.json', {})
    write_json(shared_dir() / 'published.json', {**{k: v for k, v in before.items() if k not in pending['gone']}, **pending['files']})
    save_config({**config, 'mode': config['mode'] or 'online', 'artifact': given if new_page else {**old, **given}})
    print('Saved')


# ---------- the page on this computer ----------

def page_mark():
    return hashlib.sha256(str(shared_dir().resolve()).encode()).hexdigest()[:16]


def already_open(port):
    try:
        with urllib.request.urlopen(f'http://127.0.0.1:{port}/', timeout=2) as answer:
            return answer.headers.get(MARK) == page_mark()
    except (OSError, http.client.HTTPException):
        return False


class Pages(http.server.SimpleHTTPRequestHandler):
    """Serves the home page and each project's queue, and nothing else on the computer."""

    def find(self):
        """The page asked for, as (name, bytes), or None."""
        config = load_config()
        path = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path).lstrip('/') or 'index.html'
        home = home_pages(config).get(path)
        if home is not None:
            return path, home.encode('utf-8')
        project = next((p for p in config['projects'] if p.get('path') and path.startswith(p['id'] + '/')), None)
        if not project or not (pathlib.Path(project['path']) / 'queue.json').exists():
            return None
        file = public_files(pathlib.Path(project['path'])).get(path)
        return (file.name, file.read_bytes()) if file and file.is_file() else None

    def send_head(self):
        if self.headers.get('Host', '').rsplit(':', 1)[0] not in ('127.0.0.1', 'localhost'):
            self.send_error(403)
            return None
        try:
            found = self.find()
        except (Problem, OSError) as e:
            self.send_error(500, str(e).encode('ascii', 'ignore').decode().replace('\n', ' ')[:200])
            return None
        if not found:
            self.send_error(404)
            return None
        name, body = found
        self.send_response(200)
        self.send_header('Content-Type', self.guess_type(name))
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header(MARK, page_mark())
        self.end_headers()
        return io.BytesIO(body)

    def log_message(self, *args):
        """Quiet: this runs in the background."""


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128          # a page opens many live previews at once
    daemon_threads = True
    allow_reuse_address = os.name != 'nt'     # on Windows, reuse would share a port another program is using


def cmd_serve(args):
    try:
        server = Server(('127.0.0.1', args.port), Pages)
    except OSError:
        server = None if already_open(args.port) else Server(('127.0.0.1', 0), Pages)   # busy: another program has it
    url = f'http://127.0.0.1:{server.server_address[1] if server else args.port}/'
    print(f'Design queue: {url}' + ('' if server else ' (it was already open)'), flush=True)
    if not args.no_browser:
        webbrowser.open(url)
    if not server:
        return
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()


def parser():
    p = argparse.ArgumentParser(prog='dq.py', description='Design Queue')
    sub = p.add_subparsers(dest='command', required=True)

    def command(name, run, text):
        c = sub.add_parser(name, help=text, description=text)
        c.set_defaults(run=run)
        return c

    c = command('init', cmd_init, 'start a queue in this project')
    c.add_argument('--name', required=True)
    c.add_argument('--id')
    c.add_argument('--color')
    c = command('settings', cmd_settings, 'show or change the shared settings')
    c.add_argument('--mode', choices=['online', 'local'])
    c.add_argument('--lang', choices=['en', 'pt'])
    c = command('project', cmd_project, "change this project's name, color or logo on the home page")
    c.add_argument('--id', help='only for a project that lives on another computer')
    c.add_argument('--name')
    c.add_argument('--color')
    c.add_argument('--logo')
    c = command('add', cmd_add, 'put a finished design in the queue')
    c.add_argument('design')
    command('build', cmd_build, 'rebuild the pages after changing an option')
    c = command('pick', cmd_pick, 'mark the option the person picked')
    c.add_argument('design')
    c.add_argument('option')
    c.add_argument('--note', help='a short change they asked for with the pick')
    c = command('status', cmd_status, 'mark a design as waiting, being redone or ready to test')
    c.add_argument('design')
    c.add_argument('status', choices=sorted(STATUS_WORDS))
    c = command('done', cmd_done, 'take a design off the queue once it is live')
    c.add_argument('design')
    command('list', cmd_list, "list this project's designs")
    command('sample', cmd_sample, 'add the sample design')
    c = command('upload', cmd_upload, 'print the files to send to the online page')
    c.add_argument('--all', action='store_true', help='every file, for a new page')
    c = command('published', cmd_published, 'save that the last upload is online')
    c.add_argument('--slug')
    c.add_argument('--url')
    c = command('serve', cmd_serve, 'open the queue on this computer')
    c.add_argument('--port', type=int, default=DEFAULT_PORT)
    c.add_argument('--no-browser', action='store_true')
    return p


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    args = parser().parse_args(argv)
    try:
        args.run(args)
    except (Problem, OSError) as e:
        print(f'Design Queue: {e}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
