# Python Architecture

Follow the package layout this repo already uses. Do not introduce a
second source root or a second application framework.

## Boundaries

- A new feature goes in its own package under the existing package root.
- Shared helpers stay in the existing shared module. Do not create a
  parallel utility tree for a small change.
- Config (`pyproject.toml`, `requirements.txt`, `setup.py`) stays
  consistent with neighbors.

## When analyzing an unfamiliar Python repo

1. Read `pyproject.toml` or `requirements.txt`, and `tikal.project.md`.
2. Skim the existing entrypoint and one complete package.
3. Copy that package's shape. Then change code.
