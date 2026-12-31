---
name: setup
description: Check that Full Ballistic and the plugins it relies on are installed and working, and offer optional extras. Use right after installing Full Ballistic, when one of its plugins is missing or failing, or when the user asks to set it up.
---

# Set up Full Ballistic

1. Run `claude plugin list`. Check `full-ballistic`, `ecc`, `oh-my-claudecode`, `brag` and `vercel`: installed, enabled, no errors.
2. For anything missing, show the user these commands, say what each source is, and run them only after a yes:

| Plugin | Add its catalog | Install |
|---|---|---|
| ECC | `claude plugin marketplace add affaan-m/ECC` | `claude plugin install ecc@ecc` |
| oh-my-claudecode | `claude plugin marketplace add https://github.com/Yeachan-Heo/oh-my-claudecode.git` | `claude plugin install oh-my-claudecode@omc` |
| brag | `claude plugin marketplace add latent-spaces/brag` | `claude plugin install brag@brag` |
| Vercel | `claude plugin marketplace add anthropics/claude-plugins-official` | `claude plugin install vercel@claude-plugins-official` |

3. Offer oh-my-claudecode's own setup, `/oh-my-claudecode:omc-setup`. Tell the user it can change their Claude settings.
4. Offer these extras once, as one multiple-choice question. They are separate projects by other authors. Read what each one does and wait for a yes before installing it:
   - GSAP animation skills: `npx skills add greensock/gsap-skills -g`
   - find-skills, a skill search: `npx skills add vercel-labs/skills --skill find-skills -g`
   - Trail, a code map: npm package `@trailhq/trail-code`
5. Finish with one line on what works and what is missing, then how to start: open a project, ask for something, and pick "Full ballistic".

To stop the question at the start of each session, the user can add one line to `~/.claude/CLAUDE.md`: "Full Ballistic default mode: plain" (or "full ballistic").
