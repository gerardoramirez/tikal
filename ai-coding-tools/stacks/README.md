# Stacks

Each directory here is a project type, except `_template/`. Agents load a
stack only when `tikal.yaml` lists that type or another type implies it
(see `processes/getting-started.md`). `_template/` is a copy source.

| Directory | Enable with | Also loads |
|---|---|---|
| `flutter/` | `project.types: [flutter]` | — |
| `typescript/` | `project.types: [typescript]` | — |
| `astro/` | `project.types: [astro]` | `typescript` |
| `python/` | `project.types: [python]` | — |
| `_template/` | copy, then register | not loaded |

`_template/` is not a project type and has no detection marker. To add a stack, copy `stacks/_template/` to `stacks/<type>/`, replace the placeholders, register detection markers (and `STACK_IMPLIES` if it has a base) in `scripts/resolve_stack.py`, and add the type to `KNOWN_STACKS` in `scripts/init_project.py`.
