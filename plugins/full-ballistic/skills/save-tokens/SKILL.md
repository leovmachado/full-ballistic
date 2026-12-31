---
name: save-tokens
description: Rules for using agents without burning through the plan's usage, covering model choice, one reviewer per piece, one full test run and short output. Use before starting several agents, when usage is running high, or when the user asks to save Claude tokens or usage. In plain mode, use only when the user asks for it.
---

# Save tokens

- **Do small things yourself.** An agent is worth it only for work that is large or truly independent.
- **Find code cheaply.** If a code map tool is set up, use it before broad searches or reading whole files. Put that in every agent's brief.
- **Match the model to the job.** Mid-size models for routine work: merges, test runs, polish, mechanical fixes, docs. The top model only for databases, money, permissions, security and hard design.
- **One reviewer per piece,** covering everything relevant, instead of several reading the same code. High-risk pieces are the exception.
- **One full test run per piece,** plus one combined run before release. After a failure, rerun only what failed.
- **Separate databases for parallel agents,** each with its own ports. Never reset a shared one. Keep it to three at a time.
- **Stop when tools stall.** After two timeouts in a row, stop and tell the user.
- **Short output.** Read the end of a log, not all of it. Agents report results, not their process.
