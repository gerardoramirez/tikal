---
name: tikal-ui
description: Review or build a user interface with the Tikal ui process. Use for pages, layout, and visual design. Leave this skill unused for ordinary code edits that do not change the interface.
---

# Tikal UI

Process id: `ui`

Open this process when building or reviewing a user interface. Leave it closed for ordinary edits that do not change the interface. The resolver also prints the prose process, because interface copy follows it.

## Find the resolver

Locate `resolve_process.py` in this order:

1. If `TIKAL_HOME` is set, use `$TIKAL_HOME/ai-coding-tools/scripts/resolve_process.py` when that clone root exists, or `$TIKAL_HOME/scripts/resolve_process.py` when `TIKAL_HOME` is the `ai-coding-tools` directory.
2. Otherwise walk up from the workspace for `ai-coding-tools/scripts/resolve_process.py`.
3. Otherwise use `~/.tikal/ai-coding-tools/scripts/resolve_process.py`. `~/.tikal` is the clone root or a symlink to it.

Run that script with `python3` and the process id. Read only the paths it prints. Do not load the router or any other process.
