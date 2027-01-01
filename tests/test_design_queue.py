"""Run with: python3 -m unittest discover tests"""
import concurrent.futures
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

PLUGIN = pathlib.Path(__file__).resolve().parent.parent / 'plugins' / 'design-queue'
SCRIPT = PLUGIN / 'scripts' / 'dq.py'
sys.path.insert(0, str(SCRIPT.parent))
import dq  # noqa: E402


class QueueTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = pathlib.Path(temp.name).resolve()
        self.home = self.base / 'home'
        self.project = self.make_project('shop', 'Corner Café')
        self.queue = self.project / 'design-queue'

    def make_project(self, folder, name):
        project = self.base / folder
        project.mkdir()
        self.run_dq('init', '--name', name, cwd=project)
        return project

    def run_dq(self, *args, cwd=None, ok=True):
        done = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd or self.project, text=True, encoding='utf-8',
                              capture_output=True, env={**os.environ, 'DESIGN_QUEUE_HOME': str(self.home)})
        self.assertEqual(done.returncode == 0, ok, done.stdout + done.stderr)
        self.assertNotIn('Traceback', done.stderr)
        return done.stdout if ok else done.stderr

    def make_design(self, design='settings', **changes):
        folder = self.queue / design
        folder.mkdir()
        for key in 'ABC':
            (folder / f'option-{key}.html').write_text('<p>theme state</p>', encoding='utf-8')
        item = {'name': 'Settings', 'recommendation': 'B', 'why': 'Shorter.',
                'options': [{'key': k, 'title': k, 'line': k} for k in 'ABC'], **changes}
        (folder / 'queue-item.json').write_text(json.dumps(item), encoding='utf-8')
        return folder

    def items(self):
        return json.loads((self.queue / 'items.json').read_text(encoding='utf-8'))

    def upload(self, *args):
        return json.loads(self.run_dq('upload', *args))

    def test_init_makes_a_plain_id_and_refuses_a_second_time(self):
        self.assertEqual(json.loads((self.queue / 'queue.json').read_text(encoding='utf-8'))['id'], 'corner-cafe')
        self.assertIn('already has', self.run_dq('init', '--name', 'Again', ok=False))

    def test_two_projects_cannot_share_an_id(self):
        other = self.base / 'other'
        other.mkdir()
        self.assertIn('already uses', self.run_dq('init', '--name', 'Corner Cafe', cwd=other, ok=False))

    def test_sample_builds_without_warnings_in_both_languages(self):
        for lang, word in (('en', 'Coffee'), ('pt', 'cafeteria')):
            with self.subTest(lang):
                self.run_dq('settings', '--lang', lang)
                project = self.make_project('p-' + lang, 'P ' + lang)
                self.assertNotIn('Check:', self.run_dq('sample', cwd=project))
                page = (project / 'design-queue' / 'index.html').read_text(encoding='utf-8')
                self.assertIn(word, page)
                self.assertIn(f'<html lang="{lang}">', page)
                self.assertNotIn('{{', page + (project / 'design-queue/sample-coffee/option-A.html').read_text(encoding='utf-8'))

    def test_a_design_goes_from_waiting_to_picked_to_done(self):
        self.make_design()
        self.run_dq('add', 'settings')
        self.assertEqual(self.items()[0]['status'], '')
        self.run_dq('pick', 'settings', 'b', '--note', 'bigger buttons')
        self.assertEqual(self.items()[0]['status'], 'B, bigger buttons')
        self.run_dq('status', 'settings', 'test')
        self.assertEqual(self.items()[0]['status'], 'todo')
        self.run_dq('done', 'settings')
        self.assertEqual(self.items(), [])
        self.assertTrue((self.queue / '_done/settings/option-A.html').exists())

    def test_the_same_id_can_be_done_twice_without_losing_files(self):
        for _ in range(2):
            self.make_design()
            self.run_dq('add', 'settings')
            self.run_dq('done', 'settings')
        self.assertEqual(sorted(p.name for p in (self.queue / '_done').iterdir()), ['settings', 'settings-2'])

    def test_broken_designs_are_refused_with_a_reason(self):
        cases = {'rec': ({'recommendation': 'D'}, 'not one of'), 'one': ({'options': [{'key': 'A', 'title': 'a', 'line': 'a'}], 'recommendation': 'A'}, '2 to 4'),
                 'why': ({'why': ''}, 'needs why'), 'dev': ({'device': 'tv'}, 'device'), 'first': ({'first': 'x'}, 'not one of its states')}
        for design, (changes, reason) in cases.items():
            with self.subTest(design):
                self.make_design(design, **changes)
                self.assertIn(reason, self.run_dq('add', design, ok=False))
        self.assertIn('lowercase', self.run_dq('add', '../evil', ok=False))
        self.assertIn('no option', self.pick_missing())

    def pick_missing(self):
        self.make_design('fine')
        self.run_dq('add', 'fine')
        return self.run_dq('pick', 'fine', 'D', ok=False)

    def test_text_cannot_break_out_of_the_page(self):
        self.make_design(name='</script><script>alert(1)</script>')
        self.run_dq('add', 'settings')
        self.assertNotIn('</script><script>alert', (self.queue / 'index.html').read_text(encoding='utf-8'))

    def test_outside_pictures_and_absolute_paths_are_reported(self):
        folder = self.make_design()
        (folder / 'option-A.html').write_text('theme <img src="https://x.test/a.png"><script src="/a.js"></script>', encoding='utf-8')
        out = self.run_dq('add', 'settings')
        self.assertIn('another site', out)
        self.assertIn('absolute path', out)

    def test_upload_sends_only_what_changed_and_nothing_private(self):
        folder = self.make_design()
        (folder / '.env').write_text('SECRET=1', encoding='utf-8')
        (folder / 'notes.md').write_text('private', encoding='utf-8')
        self.run_dq('add', 'settings')
        first = [f['as'] for f in self.upload()['files']]
        self.assertIn('index.html', first)
        self.assertIn('corner-cafe/settings/option-A.html', first)
        self.assertFalse([f for f in first if '.env' in f or 'notes' in f or 'queue-item' in f or 'queue.json' in f])
        self.run_dq('published', '--slug', 's', '--url', 'https://u.test')
        self.assertEqual(self.upload()['files'], [])
        self.assertEqual(self.upload()['artifact'], {'slug': 's', 'url': 'https://u.test'})
        self.run_dq('done', 'settings')
        after = self.upload()
        self.assertIn('corner-cafe/settings/option-A.html', after['remove'])
        self.assertIn('corner-cafe/items.json', [f['as'] for f in after['files']])

    def test_one_project_never_removes_another(self):
        self.run_dq('upload')
        self.run_dq('published')
        other = self.make_project('pad', 'Pad')
        self.assertEqual(json.loads(self.run_dq('upload', cwd=other))['remove'], [])

    def test_uploads_from_two_projects_are_remembered_apart(self):
        other = self.make_project('pad', 'Pad')
        self.run_dq('upload')
        self.run_dq('upload', cwd=other)
        self.run_dq('published')
        self.assertIn('pad/index.html', [f['as'] for f in json.loads(self.run_dq('upload', cwd=other))['files']])

    def test_a_new_page_gets_every_project_again(self):
        other = self.make_project('pad', 'Pad')
        for cwd in (self.project, other):
            self.run_dq('upload', cwd=cwd)
            self.run_dq('published', '--url', 'https://one.test', cwd=cwd)
        self.run_dq('upload', '--all')
        self.run_dq('published', '--url', 'https://two.test')
        self.assertIn('pad/index.html', [f['as'] for f in json.loads(self.run_dq('upload', cwd=other))['files']])

    def test_a_cloned_or_moved_project_is_listed(self):
        (self.home / 'config.json').unlink()
        moved = self.base / 'moved'
        self.project.rename(moved)
        self.run_dq('upload', cwd=moved)
        project = json.loads((self.home / 'config.json').read_text(encoding='utf-8'))['projects'][0]
        self.assertEqual((project['id'], project['path']), ('corner-cafe', str(moved / 'design-queue')))

    def test_the_sample_never_replaces_files(self):
        (self.queue / 'sample-coffee').mkdir()
        (self.queue / 'sample-coffee' / 'option-A.html').write_text('mine', encoding='utf-8')
        self.run_dq('sample', ok=False)
        self.assertEqual((self.queue / 'sample-coffee' / 'option-A.html').read_text(encoding='utf-8'), 'mine')

    def test_changing_the_language_updates_the_queue_pages(self):
        self.run_dq('settings', '--lang', 'pt')
        self.assertIn('<html lang="pt">', (self.queue / 'index.html').read_text(encoding='utf-8'))

    def test_logo_and_color_show_on_the_home_page(self):
        logo = self.base / 'x.svg'
        logo.write_text('<svg/>', encoding='utf-8')
        self.run_dq('project', '--color', '#112233', '--logo', str(logo))
        project = json.loads((self.queue / '_home/projects.json').read_text(encoding='utf-8'))[0]
        self.assertEqual((project['color'], project['logo']), ('#112233', 'logo.svg'))

    @unittest.skipIf(os.name == 'nt', 'links need extra rights on Windows')
    def test_a_link_out_of_the_folder_is_refused(self):
        folder = self.make_design()
        self.run_dq('add', 'settings')
        secret = self.base / 'secret.txt'
        secret.write_text('x', encoding='utf-8')
        (folder / 'pic.png').symlink_to(secret)
        self.assertIn('outside', self.run_dq('upload', ok=False))

    def test_the_local_page_serves_only_the_queue(self):
        self.run_dq('sample')
        os.environ['DESIGN_QUEUE_HOME'] = str(self.home)
        self.addCleanup(os.environ.pop, 'DESIGN_QUEUE_HOME')
        server = dq.Server(('127.0.0.1', 0), dq.Pages)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        threading.Thread(target=server.serve_forever, daemon=True).start()

        def get(path, host='127.0.0.1'):
            request = urllib.request.Request(f'http://127.0.0.1:{server.server_address[1]}{path}', headers={'Host': host})
            try:
                with urllib.request.urlopen(request) as answer:
                    return answer.status
            except urllib.error.HTTPError as e:
                e.close()
                return e.code
        for path in ('/', '/projects.json', '/corner-cafe/index.html', '/corner-cafe/sample-coffee/option-A.html?theme=dark'):
            self.assertEqual(get(path), 200, path)
        for path in ('/corner-cafe/queue.json', '/../config.json', '/corner-cafe/%2e%2e/%2e%2e/home/config.json', '/etc/passwd'):
            self.assertEqual(get(path), 404, path)
        self.assertEqual(get('/', 'evil.test'), 403)

        with concurrent.futures.ThreadPoolExecutor(20) as pool:
            self.assertEqual(set(pool.map(get, ['/', '/projects.json'] * 100)), {200})
        again = self.run_dq('serve', '--no-browser', '--port', str(server.server_address[1]))
        self.assertIn('already open', again)


if __name__ == '__main__':
    unittest.main()
