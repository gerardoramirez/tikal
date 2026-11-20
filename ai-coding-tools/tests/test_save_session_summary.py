import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import save_session_summary  # noqa: E402


class SaveSessionSummaryTests(unittest.TestCase):
    def test_extract_turns__mixed_transcript__returns_user_and_assistant_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "transcript.jsonl"
            lines = [
                json.dumps({"message": {"role": "user", "content": "hello"}}),
                json.dumps(
                    {
                        "message": {
                            "role": "assistant",
                            "content": [
                                {"type": "text", "text": "one"},
                                {"type": "tool_use", "name": "shell"},
                                "two",
                            ],
                        }
                    }
                ),
                "{not json",
                "",
                json.dumps({"message": {"role": "system", "content": "hidden"}}),
                json.dumps({"role": "user", "content": "flat"}),
            ]
            path.write_text("\n".join(lines) + "\n")
            turns = save_session_summary.extract_turns(path)

        self.assertEqual(
            turns,
            [
                ("user", "hello"),
                ("assistant", "one\ntwo"),
                ("user", "flat"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
