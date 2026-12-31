---
name: setup
description: Check that Full Ballistic and the plugins it relies on are installed and working, and offer optional extras. Use right after installing Full Ballistic, when one of its plugins is missing or failing, or when the user asks to set it up, how the kit works, or what it can do.
---

# Set up Full Ballistic

1. Run `claude plugin list`. Check `full-ballistic`, `ecc`, `oh-my-claudecode`, `brag` and `vercel`: installed, enabled, no errors.
   Also run `bun --version`. oh-my-claudecode and the Vercel plugin need bun. If it is missing, offer to install it from https://bun.sh, then run `claude plugin update oh-my-claudecode@omc` and `claude plugin update vercel@claude-plugins-official`. A note about ECC and "overrides" is normal.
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
5. Say in one line what works and what is missing. Then give a short, friendly tour in plain words, in the user's language, without jargon:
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

To stop the question at the start of each session, the user can add one line to `~/.claude/CLAUDE.md`: "Full Ballistic default mode: plain" (or "full ballistic").
