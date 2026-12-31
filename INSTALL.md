# Install Full Ballistic: steps for Claude

These steps are for Claude Code, when a user asks it to install this kit. People can follow them too. Talk to the user in their language.

## 1. Say what will be installed
Tell the user in a few lines, then ask for a yes, unless they already said yes to this list:
- **Full Ballistic**, this kit: https://github.com/leovmachado/full-ballistic
- Four plugins by other authors that it relies on: [ECC](https://github.com/affaan-m/ECC), [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode), [brag](https://github.com/latent-spaces/brag) and the [Vercel plugin](https://github.com/vercel/vercel-plugin).
- **bun**, a free tool that oh-my-claudecode and the Vercel plugin need, if it is not there yet: https://bun.sh
- Plugins can run commands on the computer. The Vercel plugin sends usage data unless `VERCEL_PLUGIN_TELEMETRY=off` is set.

## 2. Check the computer
Run `claude --version`, `git --version` and `bun --version`.
- No `git`: help the user install it from https://git-scm.com, then go on.
- No `bun`: install it before the plugins, with its official installer. If it was just installed and the command is not found, add its folder first: `export PATH="$HOME/.bun/bin:$PATH"`.
  - Mac or Linux: `curl -fsSL https://bun.sh/install | bash`
  - Windows: `powershell -c "irm bun.sh/install.ps1 | iex"`
  - If it can't be installed, go on without it and tell the user. The plugins still turn on, but some features of those two may not work.
- No `claude` command, or you can't run commands here: go to "If you can't run the commands".

## 3. Install
Run these in order, one at a time. If a catalog is already there, go on to the next line.

```bash
claude plugin marketplace add affaan-m/ECC
claude plugin marketplace add https://github.com/Yeachan-Heo/oh-my-claudecode.git
claude plugin marketplace add latent-spaces/brag
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin marketplace add leovmachado/full-ballistic
claude plugin install full-ballistic@full-ballistic
```

If one fails, show the user the error and stop. Don't copy files by hand, change settings files, or turn off safety checks to get around it.

## 4. Check
Run `claude plugin list`. `full-ballistic`, `ecc`, `oh-my-claudecode`, `brag` and `vercel` should all say enabled.

A note that ECC's packages were not installed because of "overrides" is normal, so don't report it as a problem. A note that something "needs bun" means bun was missing: install it, then run `claude plugin update oh-my-claudecode@omc` and `claude plugin update vercel@claude-plugins-official`.

## 5. Finish
Tell the user, in this order:
1. What was installed, and anything that failed.
2. Start a new Claude Code session so the kit loads.
3. Type `/full-ballistic:setup` there to check it and see the optional extras.

Then give a short, friendly tour in plain words, in the user's language, without jargon:
- **What it is:** a plugin, which is a box of skills. It gives Claude a full way of working, from the idea to the finished project.
- **How it works:** when they start building something, Claude asks "full ballistic or plain Claude?". Full is for real projects: plan, a version they can click, small pieces, and a separate reviewer. It uses more of their plan. Plain is for quick things.
- **What they can say:**
  - "Go full ballistic" to start in full mode
  - "Plan this project" to turn an idea into a plan
  - "I'm back" for a catch-up: done, now, next, needs you
  - "Free up space" to clean up leftovers, with a list to approve first
  - "Save tokens" to use less of their plan
  - "Make a proposal PDF" for a designed presentation
- **What came with it:** oh-my-claudecode runs the big jobs, ECC adds specialists, brag makes short launch videos of finished projects, and Vercel helps put websites online.
- **A first thing to try:** "Go full ballistic. I want to build a simple website for my business."

End by asking what they would like to build.

## If you can't run the commands
Give the user the block from step 3 to paste into their own terminal. If the `claude` command is missing there, they need to install Claude Code first: https://code.claude.com/docs. The kit works in Claude Code, not in the regular Claude chat.

## Update or remove
- Update: `claude plugin marketplace update full-ballistic`, then `claude plugin update full-ballistic@full-ballistic`
- Remove: `claude plugin uninstall full-ballistic@full-ballistic`, then `claude plugin prune` to also remove the plugins that came with it
