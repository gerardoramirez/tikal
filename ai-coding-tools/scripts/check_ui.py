#!/usr/bin/env python3
"""Flag mechanical tells in interface source.

Reads source files, or stdin when no path is given. Prints
path:line: rule: snippet for each hit. Does not edit the file.
Exit 0 when the source is clean, exit 2 when any line has a hit.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

PHRASES = (
    ("lovable.app", "builder"),
    ("bolt.host", "builder"),
    ("v0.dev", "builder"),
    ("base44.app", "builder"),
    ("created.app", "builder"),
    ("gptengineer", "builder"),
    ("lovable-uploads", "builder"),
    ("lovable-tagger", "builder"),
    ("Edit with Lovable", "builder"),
    ("Built with Bolt", "builder"),
    ("Built with v0", "builder"),
    ("vite.svg", "favicon"),
    ("Space Grotesk", "font"),
    ("Now in public beta", "announcement"),
    ("Sarah Chen", "persona"),
    ("Mike Tanaka", "persona"),
)

PATTERNS = (
    (re.compile(r"(?i)\[Company Name\]"), "placeholder"),
    (re.compile(r"(?i)\[insert date\]"), "placeholder"),
    (re.compile(r"Built with (?:❤️|❤|♥)"), "footer"),
    (re.compile(r"\bInter\b"), "font"),
    (re.compile(r"\bGeist\b"), "font"),
    (re.compile(r"(?i)@fontsource/(?:inter|geist|space-grotesk)\b"), "font"),
    (re.compile(r"(?i)\b(?:from|via|to)-(?:indigo|violet|purple)-\d+\b"), "gradient"),
)

CTA_PAIRS = (
    ("Get Started", "Learn More"),
    ("Start Free", "Learn More"),
    ("Book a Demo", "Learn More"),
    ("Try It Now", "Learn More"),
    ("Join the Waitlist", "Learn More"),
)

Rule = tuple[re.Pattern[str], str]


def _bounded(phrase: str) -> re.Pattern[str]:
    return re.compile(rf"(?i)\b{re.escape(phrase)}\b")


def _phrase_rule(phrase: str, rule: str) -> Rule:
    return (_bounded(phrase), rule)


RULES: tuple[Rule, ...] = (
    *(_phrase_rule(phrase, rule) for phrase, rule in PHRASES),
    *PATTERNS,
)


def _matches(pattern: re.Pattern[str], rule: str, line: str) -> list[tuple[str, str]]:
    return [(rule, match.group(0).strip()) for match in pattern.finditer(line)]


def line_hits(line: str) -> list[tuple[str, str]]:
    """Return (rule, snippet) pairs for one line, in rule order."""
    found: list[tuple[str, str]] = []
    for pattern, rule in RULES:
        found.extend(_matches(pattern, rule, line))
    return found


def _line_findings(label: str, lines: list[str]) -> list[str]:
    findings: list[str] = []
    for index, line in enumerate(lines):
        for rule, snippet in line_hits(line):
            findings.append(f"{label}:{index + 1}: {rule}: {snippet}")
    return findings


def active_cta_needles(text: str) -> list[str]:
    """Return stock button labels when a pair co-occurs in the file."""
    needles: list[str] = []
    for left, right in CTA_PAIRS:
        if _bounded(left).search(text) and _bounded(right).search(text):
            needles.extend((left, right))
    ordered: list[str] = []
    for needle in needles:
        if needle not in ordered:
            ordered.append(needle)
    return ordered


def _cta_rows(label: str, index: int, pattern: re.Pattern[str], line: str) -> list[str]:
    return [
        f"{label}:{index + 1}: stock-cta: {match.group(0).strip()}"
        for match in pattern.finditer(line)
    ]


def _rows_for_needle(label: str, lines: list[str], needle: str) -> list[str]:
    pattern = _bounded(needle)
    rows: list[str] = []
    for index, line in enumerate(lines):
        rows.extend(_cta_rows(label, index, pattern, line))
    return rows


def pair_hits(label: str, lines: list[str]) -> list[str]:
    findings: list[str] = []
    for needle in active_cta_needles("\n".join(lines)):
        for row in _rows_for_needle(label, lines, needle):
            if row not in findings:
                findings.append(row)
    return findings


def hits_in_text(label: str, text: str) -> list[str]:
    """Return `label:line: rule: snippet` for every hit in the source."""
    lines = text.splitlines()
    findings = _line_findings(label, lines)
    for row in pair_hits(label, lines):
        if row not in findings:
            findings.append(row)
    return findings


def missing_drafts(paths: list[str]) -> list[str]:
    return [raw for raw in paths if not pathlib.Path(raw).is_file()]


def read_draft(raw: str) -> str:
    return pathlib.Path(raw).read_text(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Flag mechanical tells in interface source. Does not edit the file."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Source files to check. If omitted, reads stdin.",
    )
    args = parser.parse_args(argv)

    if not args.paths:
        text = sys.stdin.read()
        if text == "":
            sys.stdout.write("No source to check.\n")
            return 0
        findings = hits_in_text("-", text)
    else:
        missing = missing_drafts(args.paths)
        if missing:
            for raw in missing:
                sys.stderr.write(f"{raw}: source file not found.\n")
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
