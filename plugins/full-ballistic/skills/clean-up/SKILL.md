---
name: clean-up
description: Safely free disk space and memory by removing what the current project left behind on this computer. Use when the user says "clean up my computer", "free up space", "limpar o computador", or asks to clean up a project's leftovers. Not for tidying code.
---

# Clean up

1. **Look first.** Measure free disk and memory. List what this project left behind, who made each thing, and whether something is using it. Never guess from a name.
2. **Show one list and wait for a clear yes** before deleting anything. Give the size of each item and what happens if it goes. Split it in two:
   - **Safe to remove:** this project made it, nothing is using it, and it can be rebuilt. For example build output, old logs, scratch files, and test databases holding only made-up data.
   - **Your call:** old app archives, extra working copies, shared caches (npm, pnpm, Xcode, Docker images), other projects' files, Downloads, Trash, cloud or external drives, and anything you are unsure about.
3. **Check extra working copies** for uncommitted work, unpushed commits, and ignored files such as `.env` before listing them. If you find any, say so and leave that copy alone.
4. **Free memory.** Stop only the idle servers, simulators, headless browsers and watchers this project started. Never close the user's apps or another session's work.
5. **Never remove, and don't offer to:** source code, uncommitted or unpushed work, real data, backups, passwords and keys, personal documents.
6. **Report in a few lines:** free space and memory before and after, and what went.

Skip anything that running agents still use.
