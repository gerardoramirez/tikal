# Changelog

Pin a submodule to a tag. `tikal.yaml` keys and paths under `ai-coding-tools/processes/` are the contract. New stacks are additive. A repository that does not list a type does not load that stack.

## 0.1.0

First tagged snapshot.

- The router loads the project overview, rules of engagement, programmer mindset, and design principles, then only the stacks named in `project.types`.
- Stacks: Flutter, TypeScript, Astro, and Python. Astro also loads TypeScript.
- `project.personal` loads `processes/personal-overlay.md`. The flag is off when it is absent.
- `project.auto_commit_message` asks for one commit message. It does not commit.
- Root `AGENTS.md` is a thin entrypoint. `docs/htdd/AGENTS.md` holds a product's HTDD rules.
