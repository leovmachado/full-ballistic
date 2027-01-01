---
name: setup
description: Set up the design queue for the first time, add a sample design to try, or explain what Design Queue is and how to use it. Use right after installing the Design Queue plugin, or when the user asks how it works, or wants to change its language, project name, color or logo.
---

# Set up the design queue

Talk to the user in their language, in plain words. The script is `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/dq.py"`; on Windows use `python` if `python3` is missing. If Python is missing, help them install it from https://www.python.org, then go on.

If they only want to know how it works, skip to step 5.

## 1. Choose where the page lives
Run `settings`. If `mode` is already set, keep it.
- You have a tool that publishes artifacts with several files (`Artifact` in Claude Code, `publish_files` in the Claude app): run `settings --mode online`. Tell them the page is private to their Claude account and holds only design samples.
- You don't: run `settings --mode local`. The page opens in their browser on this computer.

The pages come in English and Portuguese. Run `settings --lang pt` if the user writes in Portuguese, otherwise keep `en`.

## 2. Add this project
Inside the project folder, run `init --name "Project name"`. It makes a `design-queue/` folder there. In a folder that is clearly not a project (their home folder, Downloads), ask which project first.

To change how it looks on the home page: `project --name "New name" --color "#1554C0" --logo path/to/logo.svg`.

## 3. Came here from a design request?
Stop here and go back to it. Their own design is the best first example, so skip the sample.

## 4. Show a sample
Run `sample`, then load the `design-queue:open` skill and show the page. It has one sample design, a coffee shop order page, with three options to click. When they are done with it, run `done sample-coffee` and update the page the same way.

## 5. Explain it
Keep it short:
- **What it is:** one page with the designs waiting for their choice, from every project.
- **How it works:** they ask for a new screen or a redesign. Claude makes three versions they can click, says which it would choose, and waits. Nothing in their app changes until they pick.
- **On the page:** A, B and C switch versions. Desktop and Phone change the size, Light and Dark the look, and Try jumps to moments like an empty page.
- **How to pick:** just say it in the chat, like "settings page B" or "A, but with bigger buttons".
- **To skip it:** say "no options, just do it". Small fixes never go through the queue.
- **A first thing to try:** "Redesign my home page."
