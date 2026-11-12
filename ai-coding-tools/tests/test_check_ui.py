import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import check_ui  # noqa: E402

CLEAN = (
    "export function Receipt() {\n"
    "  return <button type=\"submit\">Send the receipt</button>;\n"
    "}\n"
)


def _run(argv, stdin=""):
    stdout = StringIO()
    stderr = StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        with patch("sys.stdin", StringIO(stdin)):
            exit_code = check_ui.main(argv)
    return exit_code, stdout.getvalue(), stderr.getvalue()


def _source(directory: Path, name: str, text: str) -> Path:
    path = directory / name
    path.write_text(text)
    return path


class CheckUiTests(unittest.TestCase):
    def test_check_ui__clean_component__exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = _source(Path(tmp), "Receipt.tsx", CLEAN)
            exit_code, stdout, stderr = _run([str(source)])

        self.assertEqual(exit_code, 0)
        self.assertEqual(stdout, "")
        self.assertEqual(stderr, "")

    def test_check_ui__builder_favicon_and_announcement__names_each_line(self):
        text = (
            'import { componentTagger } from "lovable-tagger";\n'
            '<link rel="icon" href="/vite.svg" />\n'
            "<p>Now in public beta</p>\n"
            '<h1 className="bg-gradient-to-r from-indigo-500 to-blue-500">Receipts</h1>\n'
        )
        with tempfile.TemporaryDirectory() as tmp:
            source = _source(Path(tmp), "index.astro", text)
            exit_code, stdout, stderr = _run([str(source)])

        self.assertEqual(exit_code, 2)
        self.assertEqual(stderr, "")
        self.assertIn(f"{source}:1:", stdout)
        self.assertIn("lovable-tagger", stdout)
        self.assertIn(f"{source}:2:", stdout)
        self.assertIn("vite.svg", stdout)
        self.assertIn(f"{source}:3:", stdout)
        self.assertIn("Now in public beta", stdout)
        self.assertIn(f"{source}:4:", stdout)
        self.assertIn("from-indigo-500", stdout)

    def test_check_ui__inter_font__hits_and_skips_interactive(self):
        text = (
            "font-family: Inter, sans-serif;\n"
            'const mode = "interactive";\n'
        )
        with tempfile.TemporaryDirectory() as tmp:
            source = _source(Path(tmp), "theme.css", text)
            exit_code, stdout, stderr = _run([str(source)])

        self.assertEqual(exit_code, 2)
        self.assertEqual(stderr, "")
        self.assertIn(f"{source}:1:", stdout)
        self.assertIn("Inter", stdout)
        self.assertNotIn(f"{source}:2:", stdout)
        self.assertNotIn("interactive", stdout)

    def test_check_ui__stock_cta_pair__names_both_labels(self):
        text = "<button>Get Started</button>\n<a>Learn More</a>\n"
        with tempfile.TemporaryDirectory() as tmp:
            source = _source(Path(tmp), "Hero.tsx", text)
            exit_code, stdout, stderr = _run([str(source)])

        self.assertEqual(exit_code, 2)
        self.assertEqual(stderr, "")
        self.assertIn(f"{source}:1:", stdout)
        self.assertIn("Get Started", stdout)
        self.assertIn(f"{source}:2:", stdout)
        self.assertIn("Learn More", stdout)

    def test_check_ui__learn_more_alone__exits_zero(self):
        text = '<a href="/pricing">Learn More</a>\n'
        with tempfile.TemporaryDirectory() as tmp:
            source = _source(Path(tmp), "Hero.tsx", text)
            exit_code, stdout, stderr = _run([str(source)])

        self.assertEqual(exit_code, 0)
        self.assertEqual(stdout, "")
        self.assertEqual(stderr, "")
