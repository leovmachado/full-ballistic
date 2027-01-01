---
name: design
description: Make three clickable design options (A, B, C) for a screen, page, redesign, layout or flow, put them in the user's design queue, and record their pick. Use before designing or redesigning a screen or page, when the user asks for design options or mockups, and when they pick one ("home page B", "go with A", "gostei da B"). Not for small exact changes like a color, a word or spacing.
---

# Design options in the queue

The user picks how something looks before it is built. Options go in the project's design queue, never straight into the real app.

Commands below use this script. Run it from inside the project. On Windows use `python` if `python3` is missing.

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/dq.py" list
```

## 1. Get the queue ready
Run `list`. If the project has no queue yet, run `settings`:
- `mode` is empty: this is their first time. Load the `design-queue:setup` skill, do its steps 1 to 3, then come back.
- `mode` is set: run `init --name "Project name"`.

## 2. Understand before drawing
- Read the real screen, its components, colors, fonts and words. For a redesign, the options keep every function the screen has today, unless the user asked to drop one.
- No app yet: take the look from what they told you. Ask one question only when the answer would change all three options.
- Use sample data that fits their subject. Never put real customer data, keys or private information in an option.

## 3. Make three options that are really different
Each one answers the same need with another idea: another layout, order or way to move through it. Three colors of one layout is one option. Name each for its idea ("One thing at a time"), not its style ("Modern").

Save them in `design-queue/<design-id>/` (the id is lowercase with hyphens, like `settings-page`):

- `option-A.html`, `option-B.html`, `option-C.html`: complete pages that work on their own. Main buttons, tabs and forms respond.
- Each page reads its address: `?view=phone|desktop&theme=light|dark&state=<key>`. Theme and state must change the page. For size, use normal responsive CSS: phone is shown 390 wide and desktop 1280 wide.
- Pictures, fonts and shared files go in the same folder, with relative paths. Don't load pictures or scripts from other sites: the online page blocks most of them.
- Finish it: readable contrast in both themes, real labels, visible keyboard focus, buttons at least 44 px on a phone, no sideways scroll at 390 px.

And `queue-item.json`, written in the user's language:

```json
{
  "name": "Settings page",
  "youSaid": "a few of their own words",
  "recommendation": "B",
  "why": "One sentence on why you would choose it.",
  "device": "phone",
  "first": "filled",
  "states": [{ "key": "filled", "label": "Filled in" }, { "key": "empty", "label": "Empty" }, { "key": "error", "label": "Error" }],
  "options": [
    { "key": "A", "title": "One long page", "line": "One sentence that says what this option is." },
    { "key": "B", "title": "Search first", "line": "..." },
    { "key": "C", "title": "Groups", "line": "..." }
  ]
}
```

`device` is `phone` or `desk`, the size it opens in. `states` are the moments worth trying; leave it out when there is only one.

## 4. Add it and check it
1. Run `add <design-id>`. Fix anything it prints after "Check:". After later changes to an option, run `build`.
2. Look at every option if you have a browser: both sizes, both themes, each state, and click the main buttons. Say so if you could not check.

## 5. Show it
Load the `design-queue:open` skill and follow it: it updates the online page, or opens the queue on this computer.

Tell the user, in a few short lines: where to look, one line per option, and which you recommend and why. End by asking which one they want. Then stop. Don't start building, even your recommendation.

## 6. When they pick
- **"Settings B":** run `pick settings-page B`. If they asked for a small change with it, add `--note "bigger buttons"`. Then build it in the real app from that option file, using the app's own components.
- **They want another round:** run `status <id> redo`, change the options, then `status <id> waiting`.
- **They mix two ("A with the header from C"):** pick the main one with the rest as the note.
- **It is built and they should try it:** `status <id> test`. Once it is live, or they say it's good, run `done <id>`. It leaves the page and its files stay in `design-queue/_done/`.

After any of these, load the `design-queue:open` skill if the queue is online, so the page matches.

Never edit `index.html`, `items.json` or `_home/` by hand: the script rebuilds them.
