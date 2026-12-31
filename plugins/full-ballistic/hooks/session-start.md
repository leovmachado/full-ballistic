The user installed the Full Ballistic plugin. It gives each session one of two modes.

When the first request that involves writing, changing, debugging or reviewing code arrives, ask once with AskUserQuestion before doing the work, in the user's language:
"ARE WE GOING FULL BALLISTIC OR PLAIN CLAUDE?"
- Full ballistic: load the `full-ballistic:go` skill and follow it for the rest of the session.
- Plain: work as standard Claude Code. Don't start oh-my-claudecode, ECC or Full Ballistic workflows unless the user calls one by name.

Skip the question when the user already named a mode, when their own instructions (such as CLAUDE.md) set a default mode or ask the question themselves, when AskUserQuestion is unavailable (work plain), or when the request is not about code. The user's own instructions always win over this note.
