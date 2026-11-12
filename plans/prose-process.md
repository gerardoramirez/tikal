# Plan: Prose Process

Give agents a short, on-demand process for user-facing prose, plus a
checker for the tells a search can see. Ordinary coding turns do not
load it.

## Problem

Published drafts pick up a recognizable rhythm: stacked fragments,
canned contrast, and a short list of overused words. Loading a long
style sheet on every coding turn would bury the files that apply to
code. Who the reader is, and whether the product belongs in the piece,
belongs in that app's `tikal.project.md`.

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

optional: refactoring.md, benchmarking.md, git.md, code-review.md
```

## Target organization

```
agent entrypoints (unchanged, still thin)
        │
        └── always ──► processes/getting-started.md
                            (same always-on set)

optional: refactoring.md, benchmarking.md, git.md, code-review.md, prose.md
                                                                          │
                                                                          └── scripts/check_prose.py
                                                                              (run on a draft; not a hook)
```

## Mechanism

1. **Process:** `ai-coding-tools/processes/prose.md`, id `prose`.
   Open for docs, release notes, in-app copy, and posts. Closed for
   code, comments, commit messages, reviews, and process files.
2. **Skill:** `tikal-prose` names that id. `link_skills.py` ships it.
   `init_project.py` does not link skills.
3. **Checker:** `scripts/check_prose.py` prints `path:line: rule: snippet`
   and exits 2 when it finds a hit. It does not edit the draft and it
   is not a hook.
4. **Router:** one optional bullet in `getting-started.md`. The always-on
   table stays as it is.

## Status

Implemented.
