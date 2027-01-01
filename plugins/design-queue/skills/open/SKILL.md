---
name: open
description: Show the user's design queue, update its online page, or open it on this computer. Use when the user asks to see, open or update the design queue, asks what designs are waiting for them, or asks for the link.
---

# Open the design queue

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/dq.py" settings`. An empty `mode` means it was never set up: load the `design-queue:setup` skill instead. To only answer what is waiting, run `list`.

## Online (`mode` is `online`)
The queue is one private Claude artifact for all their projects.

1. Run `upload`. It prints JSON: `artifact` (the page, if it exists), `home` (the main page's file), `files` to send (`as` is the name on the page, `path` is the file) and `remove`. Nothing in both lists means the page is up to date: give the link and stop.
2. Send exactly those files with the artifact tool you have. Don't add other files.
   - **`Artifact`** (Claude Code): `file_path` is always `home`, and `files` maps every other `as` to its `path`. Pass `url` when the page exists.
   - **`publish_files`** (Claude app): `files` takes the list as it is, and `remove` the other one. Pass the slug and the version that is live now.
   - **New page:** run `upload --all` first, use the title "Design queue", and leave it private.
   - **Existing page:** other projects live there too. Never replace the whole page or remove a file that isn't in `remove`.
   - **The version changed in between:** another session updated it. Send again on top of the new version.
   - **Another computer uses the same page:** before sending `projects.json`, read the one online. For each project missing here, run `project --id <id> --name "<name>" --color "<color>"`, then `upload` again.
3. Run `published --url <link>` (add `--slug <slug>` if the tool gave one) only after the upload worked.
4. Give the user the link.

If you have no such tool, or it fails twice, don't paste the files into another tool and don't look for another place to host them. Say the online page isn't available here and open it on this computer.

## On this computer (`mode` is `local`, or online isn't available)
Run `serve` in the background, so it keeps running. It prints the address and opens the browser. If it was open already, it says so and stops, which is fine. The page works only on this computer, and only while it runs: say that in one line.
