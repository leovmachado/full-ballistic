# Install Design Queue: steps for Claude

These steps are for Claude Code, when a user asks it to install the Design Queue plugin. People can follow them too. Talk to the user in their language.

Design Queue is its own plugin. It doesn't need Full Ballistic (Leo's Kit), and works next to it.

## 1. Say what will be installed
Tell the user in a few lines, then ask for a yes, unless they already said yes to this:
- **Design Queue**, from https://github.com/leovmachado/full-ballistic. When they ask for a new screen or a redesign, Claude makes three versions they can click, and waits for their pick before it builds.
- It adds a short reminder at the start of each session, and a small Python script that builds the pages. It adds a `design-queue` folder to projects that use it, and keeps its settings in `~/.design-queue`.
- The queue is a private page on their Claude account, or a page on their computer when that isn't available.

## 2. Check the computer
Run `claude --version`, `git --version` and `python3 --version` (on Windows, `python --version`). It needs Python 3.8 or newer. If something is missing, help the user install it from https://git-scm.com or https://www.python.org, then go on.

## 3. Install
Run these in order. If the catalog is already there, run `claude plugin marketplace update full-ballistic` in place of the first line.

```bash
claude plugin marketplace add leovmachado/full-ballistic
claude plugin install design-queue@full-ballistic
```

If one fails, show the user the error and stop. Don't copy files by hand, change settings files, or turn off safety checks to get around it.

## 4. Finish
Run `claude plugin list` and check that `design-queue` says enabled. Then tell the user:
1. Start a new Claude Code session inside a project, so the plugin loads.
2. Type `/design-queue:setup` there to see a sample, or just ask: "Redesign my home page."
3. To pick, say it in the chat: "B", or "A, but with bigger buttons". To skip the options, say "no options, just do it".

## If you can't run the commands
Give the user the block from step 3 to paste into their own terminal. If the `claude` command is missing there, they need to install Claude Code first: https://code.claude.com/docs. The plugin works in Claude Code, not in the regular Claude chat.

## Update or remove
- Update: `claude plugin marketplace update full-ballistic`, then `claude plugin update design-queue@full-ballistic`
- Remove: `claude plugin uninstall design-queue@full-ballistic`. The designs in each project stay.
