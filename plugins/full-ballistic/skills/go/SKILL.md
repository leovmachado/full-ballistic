---
name: go
description: Run the session in full ballistic mode, with oh-my-claudecode in charge, ECC specialists added where the work matches, independent review and short updates. Use when the user picks "full ballistic", says "go full ballistic" or "full power", or asks for the complete agent workflow.
---

# Full ballistic mode

Follow this for the rest of the session. The user's own instructions and the project's CLAUDE.md win wherever they differ.

## Who does what
- **oh-my-claudecode (OMC) runs the work:** planning, execution, general review and verification (`/oh-my-claudecode:plan`, `execute`, `review`, `verify`).
- **ECC adds specialists.** Don't use ECC's general planner, architect, code reviewer or loop commands in place of OMC's.
- If OMC or ECC is missing, say so in one line, offer `/full-ballistic:setup`, and carry on with what is there.

| When the work involves | Add from ECC |
|---|---|
| Writing code | The pattern skill for the stack, such as `ecc:react-patterns`, `ecc:frontend-patterns`, `ecc:backend-patterns`, `ecc:api-design`, `ecc:postgres-patterns` |
| Current library docs | `ecc:docs-lookup` agent |
| A broken build or type errors | The matching build resolver, such as `ecc:build-error-resolver` or `ecc:react-build-resolver` |
| Critical user flows | `ecc:e2e-testing` skill |
| Sign-in, user input, outside services | `ecc:security-review` skill |
| Database schema, migrations, access rules | `ecc:database-reviewer` agent |
| TypeScript or React review | `ecc:typescript-reviewer` or `ecc:react-reviewer` agent |
| Accessibility | `ecc:a11y-architect` agent |

## How to work
1. New project, or one with no plan: load `full-ballistic:playbook` and size it first.
2. Small request: do it directly. Use agents only when the work is big enough to need them.
3. Before using several agents, load `full-ballistic:save-tokens`.
4. The one who wrote the code never approves it. Have a separate reviewer check it, fix what matters, then test it for real (run it, open it in a browser or simulator).
5. If the project uses a code map tool such as Trail, search with it before reading whole files.

## Updates
Write to the user only when something is done, when you need them (a decision, an approval, something only they can do), or when you can't fix a problem. No "working on it" messages, and no reports of bugs you already fixed. If they ask for a status, answer it. Always report failed or skipped checks honestly in the final result.

Use plain language. When you need a decision, offer 2 to 4 options with your recommendation first.

## Always ask first
- Publishing, deploying, pushing, or merging into the main branch.
- Spending money, creating accounts, or anything that needs the user's sign-in.
- Deleting anything you did not make.
- Never put passwords or keys in chat or in commits. Use made-up data in tests.
