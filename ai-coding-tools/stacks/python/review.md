# Python Review and Analysis

Use this when reviewing Python code or analyzing a change. Report
concrete file and symbol names.

## Tests first

- Run the repo's existing test command for the files you touched.
- Do not add a second test runner to make a change pass.

## Correctness

- Match the typing style already in the file. Add hints where neighbors
  have them. Do not introduce a second typing regime.
- Do not swallow exceptions. Match the repo's error path (raise, or a
  returned error).
- Prefer the standard library and packages the repo already depends on.

## Lint and style

- Follow the formatter and linter already in the repo. Do not add a
  second lint stack.
- Match import style, package layout, and file naming already in the repo.

## Tests

- Unit tests for logic you change.
- Name tests `subject_under_test__in_situation__does_thing` unless this
  repo already uses a different convention. Then match the repo.

## Shipping hygiene

- Secrets stay out of source. Use the project's existing env path.
- Do not commit virtualenvs, `__pycache__/`, or build output.
