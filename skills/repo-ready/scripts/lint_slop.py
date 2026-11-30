#!/usr/bin/env python3
"""Find decorative emoji and stock promotional wording in Markdown files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


EMOJI = ("🚀", "✨", "✅", "🔥", "💡", "🎯", "⚡", "🎉")
TERMS = (
    "delve",
    "tapestry",
    "unleash",
    "supercharge",
    "game-changer",
    "cutting-edge",
    "seamless",
    "robust",
    "elevate",
    "revolutionize",
    "empower",
    "comprehensive suite",
)


def visible_markdown(line: str) -> str:
    """Return prose with matched Markdown inline-code spans blanked out."""
    result = list(line)
    index = 0
    while index < len(line):
        if line[index] != "`" or (index > 0 and line[index - 1] == "\\"):
            index += 1
            continue
        end_delimiter = index
        while end_delimiter < len(line) and line[end_delimiter] == "`":
            end_delimiter += 1
        delimiter = line[index:end_delimiter]
        close = line.find(delimiter, end_delimiter)
        if close < 0:
            index = end_delimiter
            continue
        for pos in range(index, close + len(delimiter)):
            if result[pos] != "\t":
                result[pos] = " "
        index = close + len(delimiter)
    return "".join(result)


def find_violations(path: Path) -> list[tuple[int, str]]:
    violations: list[tuple[int, str]] = []
    try:
        contents = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        print(f"Could not read {path}: {error}", file=sys.stderr)
        return violations

    patterns = [(emoji, re.compile(re.escape(emoji))) for emoji in EMOJI]
    patterns += [
        (term, re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)", re.IGNORECASE))
        for term in TERMS
    ]
    for line_number, line in enumerate(contents.splitlines(), start=1):
        prose = visible_markdown(line)
        matches: list[tuple[int, str]] = []
        for label, pattern in patterns:
            matches.extend((match.start(), label) for match in pattern.finditer(prose))
        for _, label in sorted(matches):
            violations.append((line_number, label))
    return violations


def markdown_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target] if target.suffix.lower() == ".md" else []
    return sorted(path for path in target.rglob("*") if path.is_file() and path.suffix.lower() == ".md")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Markdown for decorative emoji and stock promotional wording.")
    parser.add_argument("target", nargs="?", default=".", help="Markdown file or directory to scan (default: current directory)")
    args = parser.parse_args()
    target = Path(args.target)
    if not target.exists():
        print(f"Target does not exist: {target}", file=sys.stderr)
        return 2

    files = markdown_files(target)
    violation_count = 0
    for path in files:
        for line_number, match in find_violations(path):
            print(f"{path}:{line_number}: banned match: {match}")
            violation_count += 1
    if violation_count:
        print(f"Found {violation_count} violation(s) in {len(files)} Markdown file(s).")
        return 1
    print(f"Clean: {len(files)} Markdown file(s) checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
