# Tikal Context Router

Load only the docs that match this repository. Do not open other stacks.

## 1. Resolve the project type

1. Read `tikal.yaml` at the repository root (also accept `.tikal.yaml` or `tikal.json`).
2. `project.types` is the allow-list. Example: `types: [flutter]` or `types: [astro]`.
3. Expand implied bases before loading. `astro` always includes `typescript`.
   Confirm with `python3 ai-coding-tools/scripts/resolve_stack.py` — use the
   expanded `types` list, not only the raw YAML.
4. If the config is missing, infer types:
   - `pubspec.yaml` with a top-level `flutter:` key → `flutter`
   - `astro.config.mjs` / `.ts` / `.js` → `astro` (implies `typescript`)
   - `tsconfig.json` → `typescript`
   - otherwise no stack — ask the user to add `tikal.yaml`

## 2. Load these files — and only these

| File | When |
|---|---|
| `tikal.project.md` | If it exists. Project-specific overview (commands, layout, architecture). |
| `ai-coding-tools/processes/rules-of-engagement.md` | Always. Communication and code-style guardrails. |
| `ai-coding-tools/processes/programmer-mindset.md` | Always. How the programmer thinks. |
| `ai-coding-tools/processes/design-principles.md` | Always. Shared philosophy for shaping modules and APIs. |
| `ai-coding-tools/stacks/<type>/index.md` then the files it lists | For **each** type in the **expanded** list that has a stack directory. |

Do **not** read `ai-coding-tools/stacks/*` entries that are not in the
expanded type list.

Human documentation lives in `docs/` at the repository root; do not load it as agent context.

Project plans live in `plans/` at the repository root. Do not create
app files inside `ai-coding-tools/`.

Optional process files — open only when the user is doing that work:

- `ai-coding-tools/processes/refactoring.md` — production TDD refactor
- `ai-coding-tools/processes/benchmarking.md` — speed work
- `ai-coding-tools/processes/git.md` — commit only when the user asked. When `project.auto_commit_message` is true, open this path at the end of a task that changed files and print one copy-paste line under `## Proposed commit message`: `git commit -m "why this change exists"`. The file lives on the `ai-coding-tools` link. Open that path even when a search of the app repo does not list it. Do not commit unless the user asked. The flag does not print the message by itself. A stop hook is the backup, and only after one of these is registered: `.cursor/hooks.json`, a Claude `Stop` entry, or `.codex/hooks.json`. `init_project.py` does not add that registration. The hook files for each host are in `docs/commits.md`.
- `ai-coding-tools/processes/code-review.md` — open when the task is a review; leave closed for ordinary edits
- `ai-coding-tools/processes/prose.md` — open when writing user-facing prose (docs, release notes, in-app copy, posts). Leave it closed for code, comments, and commit messages.
- `ai-coding-tools/processes/ui.md` — open when building or reviewing a user interface. Leave it closed for ordinary edits that do not change the interface. It also reads `processes/prose.md` for the copy.

A skill can open one process by id without loading this router. From a project that links this toolkit, run `python3 ai-coding-tools/scripts/resolve_process.py <id>`. `TIKAL_HOME` and `~/.tikal` are the other places that script looks. The contract is `docs/skills.md`. Calling a process does not replace this router.

Human Truth Driven Design — only when the consuming repo has the file:

- `docs/htdd/AGENTS.md` — if this file exists at the repository root, read it before implementation. It is that project's HTDD operating rules. If it does not exist, skip it. Do not infer HTDD rules, milestone folders, or product language.
- If `docs/htdd/MILESTONES/` exists, read `docs/htdd/MILESTONES/CURRENT.md` and only the folder it names. If `AGENTS.md` names a different milestone folder, or tells you to sort `MILESTONES/`, stop. Say the agent instructions are stale. Do not infer the governing milestone from folder numbers.
- `ai-coding-tools/processes/htdd-gate.md` — load only when `docs/htdd/AGENTS.md` exists, before any implementation.

If the diff touches `firebase/functions`, `firestore.rules`, or
`firestore.indexes.json`, and no stack in the expanded type list covers
that surface, say so. Still apply the HTDD gate. Do not treat those files
as ungoverned scripts. Secrets and env templates stay out of source even
when `ai-coding-tools/stacks/flutter/review.md` was not loaded.

## 3. If this is a new checkout

```bash
python3 ai-coding-tools/scripts/init_project.py --type flutter
python3 ai-coding-tools/scripts/init_project.py --type astro
python3 ai-coding-tools/scripts/init_project.py --type typescript
```

That writes `tikal.yaml`, copies `tikal.project.md` from the template, and
installs agent entrypoints. `--type astro` writes `astro` only; resolve
expands it to TypeScript + Astro. Fill in `tikal.project.md` for this repo.
