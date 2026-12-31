# Install Full Ballistic: steps for Claude

These steps are for Claude Code, when a user asks it to install this kit. People can follow them too. Talk to the user in their language.

## 1. Say what will be installed
Tell the user in a few lines, then ask for a yes, unless they already said yes to this list:
- **Full Ballistic**, this kit: https://github.com/leovmachado/full-ballistic
- Four plugins by other authors that it relies on: [ECC](https://github.com/affaan-m/ECC), [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode), [brag](https://github.com/latent-spaces/brag) and the [Vercel plugin](https://github.com/vercel/vercel-plugin).
- Plugins can run commands on the computer. The Vercel plugin sends usage data unless `VERCEL_PLUGIN_TELEMETRY=off` is set.

## 2. Check the computer
Run `claude --version` and `git --version`.
- No `git`: help the user install it from https://git-scm.com, then go on.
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

## 5. Finish
Tell the user, in this order:
1. What was installed, and anything that failed.
2. Start a new Claude Code session so the kit loads.
3. Type `/full-ballistic:setup` there to check it and see the optional extras.
4. Ask for something to build and pick "Full ballistic".

## If you can't run the commands
Give the user the block from step 3 to paste into their own terminal. If the `claude` command is missing there, they need to install Claude Code first: https://code.claude.com/docs. The kit works in Claude Code, not in the regular Claude chat.

## Update or remove
- Update: `claude plugin marketplace update full-ballistic`, then `claude plugin update full-ballistic@full-ballistic`
- Remove: `claude plugin uninstall full-ballistic@full-ballistic`, then `claude plugin prune` to also remove the plugins that came with it
