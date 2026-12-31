---
name: im-back
description: Give a four-part catch-up (done, now, next, needs you) checked against the real state of the project. Use when the user says "im back", "I'm back", "voltei", or asks what happened while they were away.
---

# I'm back

Check the real state first: running agents and background jobs, the project's state file if there is one, `git status` and `git log`. Don't answer from memory.

Then reply in the user's language with four short parts, in this order (translate the labels too):
1. **Done:** what was finished since their last message.
2. **Now:** what is being worked on.
3. **Next:** what comes after that.
4. **Needs you:** decisions, approvals, or things only they can do. Write "nothing" if there is nothing.

Short bullets in plain language. Leave out bugs already fixed, but say clearly if something failed, was skipped or is not verified.
