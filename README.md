# Full Ballistic (Leo's Kit)

[Português](README.pt-BR.md)

One install that gives Claude Code a complete way of working: it plans, builds a prototype you can click, builds the real thing in small pieces, has a separate reviewer check the work, and only messages you when it matters.

At the start of a coding session it asks one question: **full ballistic or plain Claude?** Pick full for real projects and plain for quick things.

## Install

This is a plugin for Claude Code with seven skills inside. You need [Claude Code](https://code.claude.com/docs), git and [bun](https://bun.sh). If you ask Claude to install the kit, it adds bun for you.

**The easy way: ask Claude.** Paste this into Claude Code:

```text
Open https://github.com/leovmachado/full-ballistic and install Leo's Kit for me. Follow the steps in INSTALL.md.
```

Claude tells you what it will install, asks for your yes, does it, and then explains how everything works. The steps it follows are in [INSTALL.md](INSTALL.md).

**Or do it yourself.** Paste these into a terminal, one at a time:

```bash
claude plugin marketplace add affaan-m/ECC
claude plugin marketplace add https://github.com/Yeachan-Heo/oh-my-claudecode.git
claude plugin marketplace add latent-spaces/brag
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin marketplace add leovmachado/full-ballistic
claude plugin install full-ballistic@full-ballistic
```

The first five add the catalogs for this kit and the projects it relies on. The last one installs everything. Then open Claude Code and run `/full-ballistic:setup` to check that everything works.

**Before you install:** plugins can run commands on your computer. ECC and oh-my-claudecode also run small scripts during a session, and full mode uses more of your plan than plain Claude. The Vercel plugin sends usage data by default; set `VERCEL_PLUGIN_TELEMETRY=off` to stop it. Look at each project first if you want to know what it does.

## What you get

| Skill | What it does | Just say |
|---|---|---|
| `go` | Full mode: oh-my-claudecode leads, ECC specialists help, someone else reviews | "go full ballistic" |
| `playbook` | Sizes the project, prototype first, then small pieces called stones | "plan this project" |
| `im-back` | Done, now, next, needs you | "I'm back" |
| `clean-up` | Frees disk and memory. Shows you a list and waits for your yes before deleting | "free up space" |
| `save-tokens` | Rules for using agents without burning through your plan | "save tokens" |
| `deck` | A designed PDF for a proposal, pitch or plan | "make a proposal PDF" |
| `setup` | Checks the install, offers extras and explains how the kit works | `/full-ballistic:setup` |

## Also here: Design Queue

A separate, smaller plugin. Ask for a new screen or a redesign and Claude makes three versions you can click, in one private page. You pick, then it builds. It works alone or next to the kit.

```text
Open https://github.com/leovmachado/full-ballistic and install the Design Queue plugin for me. Follow the steps in DESIGN-QUEUE.md.
```

More about it: [plugins/design-queue](plugins/design-queue/README.md).

## Turn things off

- Stop the question each session: add the line `Full Ballistic default mode: plain` to `~/.claude/CLAUDE.md`.
- Remove the kit: `claude plugin uninstall full-ballistic`, then `claude plugin prune` to remove the plugins that came with it.

## Credits

The four plugins below belong to their authors. They are installed from their own sources and are not copied here.

- [ECC](https://github.com/affaan-m/ECC), MIT
- [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode), MIT
- [brag](https://github.com/latent-spaces/brag), MIT
- [Vercel plugin](https://github.com/vercel/vercel-plugin), Apache 2.0

Full Ballistic's own skills are MIT licensed. This is an independent project, not made or endorsed by Anthropic or by those authors.
