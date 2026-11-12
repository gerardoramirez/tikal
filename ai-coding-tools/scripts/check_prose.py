#!/usr/bin/env python3
"""Flag mechanical tells in a prose draft.

Reads draft files, or stdin when no path is given. Prints
path:line: rule: snippet for each hit. Does not edit the file.
Exit 0 when the draft is clean, exit 2 when any line has a hit.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

BANNED_WORDS = (
    "delve",
    "leverage",
    "utilize",
    "robust",
    "seamless",
    "elevate",
    "unlock",
    "empower",
    "tapestry",
    "testament",
    "nestled",
    "bustling",
    "myriad",
    "plethora",
    "foster",
    "garner",
)

PHRASES = (
    "here's the thing",
    "the truth is",
    "the reality is",
    "at its core",
    "in today's",
    "let's dive in",
    "in conclusion",
    "ultimately",
    "at the end of the day",
    "worth naming",
    "reality check",
    "to be honest",
    "load-bearing",
)

CONTRASTS = (
    re.compile(r"(?i)\bit(?:'s| is) not\b.{0,80}?\bit(?:'s| is)\b"),
    re.compile(r"(?i)\bnot only\b.{0,80}?\bbut\b"),
    re.compile(r"(?i)\bless about\b.{0,80}?\bmore about\b"),
    re.compile(r"(?i),\s+not\s+\w+"),
)

Rule = tuple[re.Pattern[str], str]


def _word_rule(word: str) -> Rule:
    return (re.compile(rf"(?i)\b{word}\b"), word)


def _phrase_rule(phrase: str) -> Rule:
    return (re.compile(re.escape(phrase), re.IGNORECASE), phrase)


def _contrast_rule(pattern: re.Pattern[str]) -> Rule:
    return (pattern, "contrast")


RULES: tuple[Rule, ...] = (
    (re.compile("—"), "em-dash"),
    *(_word_rule(word) for word in BANNED_WORDS),
    *(_phrase_rule(phrase) for phrase in PHRASES),
    *(_contrast_rule(pattern) for pattern in CONTRASTS),
)


def _matches(pattern: re.Pattern[str], rule: str, line: str) -> list[tuple[str, str]]:
    return [(rule, match.group(0).strip()) for match in pattern.finditer(line)]


def line_hits(line: str) -> list[tuple[str, str]]:
    """Return (rule, snippet) pairs for one line, in rule order."""
    found: list[tuple[str, str]] = []
    for pattern, rule in RULES:
        found.extend(_matches(pattern, rule, line))
    return found


def hits_in_text(label: str, text: str) -> list[str]:
    """Return `label:line: rule: snippet` for every hit in the draft."""
    findings: list[str] = []
    for index, line in enumerate(text.splitlines()):
        for rule, snippet in line_hits(line):
            findings.append(f"{label}:{index + 1}: {rule}: {snippet}")
    return findings


def missing_drafts(paths: list[str]) -> list[str]:
    return [raw for raw in paths if not pathlib.Path(raw).is_file()]


def read_draft(raw: str) -> str:
    return pathlib.Path(raw).read_text(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Flag mechanical tells in a prose draft. Does not edit the file."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Draft files to check. If omitted, reads stdin.",
    )
    args = parser.parse_args(argv)

    if not args.paths:
        text = sys.stdin.read()
        if text == "":
            sys.stdout.write("No draft to check.\n")
            return 0
        findings = hits_in_text("-", text)
    else:
        missing = missing_drafts(args.paths)
        if missing:
            for raw in missing:
                sys.stderr.write(f"{raw}: draft file not found.\n")
            return 1
        findings = []
        for raw in args.paths:
            findings.extend(hits_in_text(raw, read_draft(raw)))

    if findings:
        for line in findings:
            sys.stdout.write(f"{line}\n")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
