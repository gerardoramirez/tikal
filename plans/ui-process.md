# Plan: UI Process

Give agents a short, on-demand process for user interfaces, plus a
checker for the tells a search can see. Ordinary coding turns do not
load it. Interface copy stays in the prose process.

## Problem

Generated pages share a stock layout, a stock palette, and builder
leftovers. Loading that checklist on every coding turn would bury the
files that apply to code. The copy rules already live in `prose.md`.
Restating them here would make two documents the moment one changes.

## Current organization

```
agent entrypoints (thin)
        │
        └── always ──► processes/getting-started.md
                            │
                            ├── tikal.project.md
                            ├── processes/rules-of-engagement.md
                            ├── processes/programmer-mindset.md
                            ├── processes/design-principles.md
                            └── stacks/<type>/                     if listed

optional: refactoring.md, benchmarking.md, git.md, code-review.md, prose.md
```

## Target organization

```
agent entrypoints (unchanged, still thin)
        │
        └── always ──► processes/getting-started.md
                            (same always-on set)

optional: refactoring.md, benchmarking.md, git.md, code-review.md, prose.md, ui.md
                                                                                 │
                                                                                 ├── processes/prose.md
                                                                                 │     (interface copy)
                                                                                 └── scripts/check_ui.py
                                                                                     (run on source; not a hook)
```

## Mechanism

1. **Process:** `ai-coding-tools/processes/ui.md`, id `ui`.
   Open when building or reviewing a user interface. Closed for
   ordinary edits that do not change the interface.
2. **Copy:** the resolver also prints `processes/prose.md`. This file
   does not restate those rules.
3. **Skill:** `tikal-ui` names that id. `link_skills.py` ships it.
   `init_project.py` does not link skills.
4. **Checker:** `scripts/check_ui.py` prints `path:line: rule: snippet`
   and exits 2 when it finds a hit. It flags builder fingerprints,
   stock fonts, the default gradient stops, and the stock button pair.
   It does not judge layout or imagery, and it is not a hook.
5. **Router:** one optional bullet in `getting-started.md`. The always-on
   table stays as it is.

## Status

Implemented.
