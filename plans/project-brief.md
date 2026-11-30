# Plan: Project Brief

Give agents an on-demand process for turning a product idea or project
prompt into a first-launch brief before any code. Ordinary coding turns
do not load it.

Size: Small. One workflow, registered the same way as the other
on-demand processes.

## Problem

A project prompt can hold a long-term concept and a narrower first
launch in the same text. Research, revenue, and participation rules
often apply only to that launch, and some routes are named and left
unestablished. An agent that treats every sentence as a requirement
builds the concept, invents the missing route, and stores a price or
recommendation as a bare result when the prompt's point was the reason
behind it.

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

optional: refactoring.md, benchmarking.md, git.md, code-review.md,
          prose.md, ui.md
```

## Target organization

```
agent entrypoints (unchanged, still thin)
        │
        └── always ──► processes/getting-started.md
                            (same always-on set)

optional: refactoring.md, benchmarking.md, git.md, code-review.md,
          prose.md, ui.md, project-brief.md
```

The filled brief for a product repo is `plans/<short-name>-brief.md` at
that repo's root. It does not go in `ai-coding-tools/`, and it does not
replace `tikal.project.md`.

## Mechanism

1. **Process:** `ai-coding-tools/processes/project-brief.md`, id
   `project-brief`. Open when a product idea, pitch, or project prompt
   has to become a build. Closed for ordinary edits in a repo whose
   scope is already written down.
2. **Skill:** `tikal-project-brief` names that id. `link_skills.py`
   ships it. `init_project.py` does not link skills.
3. **Router:** one optional bullet in `getting-started.md`. The
   always-on table stays as it is.
4. **No checker.** The failure is scope, which a search cannot see.

## Revision

A second prompt was a three-sided service run mostly by people. The
first version of this process assumed a product with two sides and a
result that needed a reason. The brief now also records every side,
which side is signed first, the proof that replaces a failed signal,
models the source refuses, and which steps stay hand work.

## Status

Implemented. The revision is in `processes/project-brief.md`.
