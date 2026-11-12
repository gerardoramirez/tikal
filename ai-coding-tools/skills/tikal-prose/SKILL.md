---
name: tikal-prose
description: Revise user-facing prose with the Tikal prose process. Use for docs, release notes, in-app copy, and posts. Leave this skill unused for code, comments, and commit messages.
---

# Tikal prose

Process id: `prose`

Open this process when writing user-facing prose: docs, release notes, in-app copy, posts. Leave it closed for code, comments, commit messages, reviews, and process files.

## Find the resolver

Locate `resolve_process.py` in this order:

1. If `TIKAL_HOME` is set, use `$TIKAL_HOME/ai-coding-tools/scripts/resolve_process.py` when that clone root exists, or `$TIKAL_HOME/scripts/resolve_process.py` when `TIKAL_HOME` is the `ai-coding-tools` directory.
2. Otherwise walk up from the workspace for `ai-coding-tools/scripts/resolve_process.py`.
3. Otherwise use `~/.tikal/ai-coding-tools/scripts/resolve_process.py`. `~/.tikal` is the clone root or a symlink to it.

Run that script with `python3` and the process id. Read only the paths it prints. Do not load the router or any other process.
