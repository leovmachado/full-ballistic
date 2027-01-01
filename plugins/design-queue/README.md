# Design Queue

Ask Claude Code for a new screen or a redesign and get three versions you can click, in one page. Pick one, and only then does Claude build it.

- **Automatic:** a short reminder at the start of each session has Claude offer options before it changes how something looks. Small fixes skip it.
- **One page for every project:** switch between A, B and C, Desktop and Phone, Light and Dark, and moments like an empty page. Each design comes with Claude's recommendation.
- **Private:** the page lives on your Claude account, or on your computer when artifacts aren't available.
- **English and Portuguese** pages.

| Skill | What it does | Just say |
|---|---|---|
| `design` | Makes the three options and records your pick | "redesign my settings page", "B" |
| `open` | Shows the queue or updates the page | "open my design queue" |
| `setup` | First setup, a sample to try, and how it works | `/design-queue:setup` |

It needs Python 3.8 or newer and no other packages. Designs are kept in each project's `design-queue/` folder, and shared settings in `~/.design-queue`. Install steps are in `DESIGN-QUEUE.md` at the top of the repository.
