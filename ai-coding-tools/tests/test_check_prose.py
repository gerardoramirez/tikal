import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import check_prose  # noqa: E402

CLEAN = (
    "You're looking at the invoice the customer already paid. "
    "The line for labor is still open, so the total on the screen "
    "and the total they were quoted don't match. "
    "Fix that line before you send the receipt.\n"
)


def _run(argv, stdin=""):
    stdout = StringIO()
    stderr = StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        with patch("sys.stdin", StringIO(stdin)):
            exit_code = check_prose.main(argv)
    return exit_code, stdout.getvalue(), stderr.getvalue()


def _draft(directory: Path, name: str, text: str) -> Path:
    path = directory / name
    path.write_text(text)
    return path


class CheckProseTests(unittest.TestCase):
    def test_check_prose__clean_paragraph__exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            draft = _draft(Path(tmp), "draft.md", CLEAN)
            exit_code, stdout, stderr = _run([str(draft)])

        self.assertEqual(exit_code, 0)
        self.assertEqual(stdout, "")
        self.assertEqual(stderr, "")

    def test_check_prose__em_dash_delve_and_canned_opener__names_each_line(self):
        text = (
            "The receipt still shows the old total.\n"
            "The notes delve into the old invoices.\n"
            "A pause — then the total.\n"
            "Here's the thing: the receipt is wrong.\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            draft = _draft(Path(tmp), "draft.md", text)
            exit_code, stdout, stderr = _run([str(draft)])

        self.assertEqual(exit_code, 2)
        self.assertEqual(stderr, "")
        self.assertIn(f"{draft}:2:", stdout)
        self.assertIn("delve", stdout)
        self.assertIn(f"{draft}:3:", stdout)
        self.assertIn("em-dash", stdout)
        self.assertIn(f"{draft}:4:", stdout)
        self.assertIn("Here's the thing", stdout)

    def test_check_prose__robust__hits_word_and_skips_robustness(self):
        text = (
            "The parser is robust.\n"
            "The robustness of the parser comes from the tests.\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            draft = _draft(Path(tmp), "draft.md", text)
            exit_code, stdout, stderr = _run([str(draft)])

        self.assertEqual(exit_code, 2)
        self.assertEqual(stderr, "")
        self.assertIn(f"{draft}:1:", stdout)
        self.assertIn("robust", stdout)
        self.assertNotIn(f"{draft}:2:", stdout)
        self.assertNotIn("robustness", stdout)
