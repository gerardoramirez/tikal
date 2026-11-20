# Python Commands

Use the test runner, type checker, and linter already configured in this
repo. Do not add pytest, ruff, or mypy unless the user asks.

If the repo defines a task runner, prefer it. Otherwise:

```bash
python3 -m unittest discover -s tests -v
```

After Python edits, run the tests that cover the change before calling
the work done.
