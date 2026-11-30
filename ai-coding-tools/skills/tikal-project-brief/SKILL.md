---
name: tikal-project-brief
description: Turn a product idea or project prompt into a first-launch brief before writing code. Use when the user pastes a concept, pitch, or marketplace idea and wants a project, a build, or a prompt for one. Leave this skill unused for ordinary edits in a repo whose scope is already written down.
---

# Tikal project brief

Process id: `project-brief`

Open this process when a product idea, pitch, or project prompt has to become a build. Leave it closed for ordinary edits in a repo whose scope is already written down.

## Find the resolver

Locate `resolve_process.py` in this order:

1. If `TIKAL_HOME` is set, use `$TIKAL_HOME/ai-coding-tools/scripts/resolve_process.py` when that clone root exists, or `$TIKAL_HOME/scripts/resolve_process.py` when `TIKAL_HOME` is the `ai-coding-tools` directory.
2. Otherwise walk up from the workspace for `ai-coding-tools/scripts/resolve_process.py`.
3. Otherwise use `~/.tikal/ai-coding-tools/scripts/resolve_process.py`. `~/.tikal` is the clone root or a symlink to it.

Run that script with `python3` and the process id. Read only the paths it prints. Do not load the router or any other process.
