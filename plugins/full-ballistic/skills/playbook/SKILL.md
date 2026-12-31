---
name: playbook
description: Plan and run a project from idea to release, sized to fit, with a clickable prototype first and then small reviewed steps called stones. Use when starting a new project or app, when a project has no plan yet, or when the user asks how to organize, plan or break down a build. In plain mode, use only when the user asks for it.
---

# Project playbook

Keep the principles, scale the ceremony. The project's own documents win where they differ.

## 1. Size it
Pick a size, tell the user in one line, and follow that column. When unsure, pick the bigger size for anything with logins, other people's data, money or children.

| | Small (a script, one page, a fix) | Medium (a few screens, maybe a login) | Large (several roles, private data, payments, app stores) |
|---|---|---|---|
| Plan | Short plan in chat | Spec, decisions file, roadmap | Spec, gap check, roadmap, architecture, second opinion |
| Prototype | None, or one mock screen | Clickable, sample data | Look options first, then clickable per role |
| Stones | None: build, review, test | S0a and a handful more | S0a, S0b, S1, S2a, S2b and so on |
| Review | 1 reviewer | 1 reviewer covering code and security | By risk (section 4) |
| Records | Chat | State, decisions and notes files | Everything in section 5 |

## 2. Plan
1. Write the idea up as a short spec.
2. Find the gaps and risks. Send open questions in groups, each with a recommended answer, and keep going on the recommendation where it is safe.
3. Answers become numbered decisions in `docs/decisions.md`, which overrides other documents.
4. Write the roadmap. The user approves it before the build.

## 3. Prototype first
Build a clickable prototype on sample data before any real back end. The user tries it and sends changes until they are happy; then it is the approved design. Only after that connect the database, logins, payments and outside services.

No screens (an API or a command-line tool)? The prototype is a working run on sample input with the outside services faked.

## 4. Build in stones
A stone is a small piece that can be finished, reviewed and tried.
- **S0a:** setup, security basics, core rules.
- **S0b:** early tests of whatever could sink the project (payments, sign-in codes, an outside service).
- **Middle stones:** one area each. Split big ones into a, b, c.
- **Last stones:** backups and a restore test, installers or stores, a real-world test, then the release.
- **Waiting list:** work that depends on something only the user can do.

Each stone has a short plan file: goal, steps, and what is not in it. Every stone follows the same loop:

plan → build → independent review → fixes → re-check → test it by hand → the user checks it when they can

Start the next stone on its own branch without waiting for that last check. Going online, merging into main and spending money do wait for the user.

**Review by risk.** High risk (logins, roles, private data, payments): cover code, security, framework and database, re-check the fixes, and do a full hands-on test. Low risk (content, polish): one combined review.

**Tests, cheapest first:** logic tests, database access-rule tests, calls straight to the server that skip the app, then a hands-on run as each type of user. Use made-up data until launch.

## 5. Records
So any session can pick up the work:
- `docs/PROJECT_STATE.md`: where things stand. Read first, updated at the end of each working turn.
- `docs/decisions.md`: numbered decisions.
- `docs/plan/ROADMAP.md`, plus one plan per stone.
- `docs/DEVELOPMENT_LOG.md`: what was built, when, and how it was checked.
- `docs/OWNER_NOTES.md`: later ideas and questions waiting for the user.

Mark any legal text you draft as "not reviewed by a lawyer".
