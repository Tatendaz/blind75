#!/usr/bin/env python3
"""Check that README progress and logs/ agree.

Rules:
- The README lists exactly 75 problems, numbered 1 to 75 with no gaps.
- A row marked solved has a YYYY-MM-DD date and links to a log that exists.
- A row with a log link also has a date, and vice versa.
- Every log in logs/ (except TEMPLATE.md) is linked from exactly one row.
- Every linked log has the required sections.
- The "Solved: N / 75" line matches the number of solved rows.

Exit code 0 when everything checks out, 1 otherwise (problems are printed).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

TOTAL = 75
ROW_RE = re.compile(r"^\|\s*(\d+)\s*\|(.*)\|\s*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOG_LINK_RE = re.compile(r"^\[[^\]]*\]\((logs/[^)\s]+\.md)\)$")
COUNT_RE = re.compile(r"\*\*Solved:\s*(\d+)\s*/\s*(\d+)\*\*")
REQUIRED_SECTIONS = ("My approach", "Complexity", "Hints needed", "Feedback")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING_RE = re.compile(r"^##[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")


def section_headings(text: str) -> set[str]:
    """Return the level-2 Markdown headings that sit outside fenced code blocks."""
    headings: set[str] = set()
    fence: str | None = None  # the opening delimiter, e.g. "```" or "~~~~"
    for line in text.splitlines():
        fm = FENCE_RE.match(line)
        if fence is None:
            if fm and not (fm.group(1)[0] == "`" and "`" in fm.group(2)):
                fence = fm.group(1)
                continue
        else:
            # A closing fence uses the same character, is at least as long, and has nothing after it.
            if fm and fm.group(1)[0] == fence[0] and len(fm.group(1)) >= len(fence) and not fm.group(2).strip():
                fence = None
            continue
        if fence is None:
            hm = HEADING_RE.match(line)
            if hm:
                headings.add(hm.group(1))
    return headings


def check(root: Path) -> list[str]:
    errors: list[str] = []
    readme = root / "README.md"
    if not readme.is_file():
        return ["README.md is missing"]

    numbers: list[int] = []
    linked: dict[str, int] = {}
    solved = 0
    for line in readme.read_text(encoding="utf-8").splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        num = int(m.group(1))
        cells = [c.strip() for c in m.group(2).split("|")]
        if len(cells) != 4:
            errors.append(f"row {num}: expected 5 columns, found {len(cells) + 1}")
            continue
        numbers.append(num)
        _problem, _lc, date, log = cells
        if bool(date) != bool(log):
            errors.append(f"row {num}: a solved row needs both a date and a log link")
            continue
        if not date:
            continue
        solved += 1
        if not DATE_RE.match(date):
            errors.append(f"row {num}: date '{date}' is not YYYY-MM-DD")
        lm = LOG_LINK_RE.match(log)
        if not lm:
            errors.append(f"row {num}: log cell must be a link like [log](logs/NNN-slug.md)")
            continue
        rel = lm.group(1)
        if rel in linked:
            errors.append(f"row {num}: {rel} is already linked from row {linked[rel]}")
        linked[rel] = num
        prefix = f"logs/{num:03d}-"
        if not rel.startswith(prefix):
            errors.append(f"row {num}: log file name should start with {prefix}")
        path = root / rel
        if not path.is_file():
            errors.append(f"row {num}: {rel} does not exist")
            continue
        headings = section_headings(path.read_text(encoding="utf-8"))
        for section in REQUIRED_SECTIONS:
            if section not in headings:
                errors.append(f"{rel}: missing section '## {section}'")

    if sorted(numbers) != list(range(1, TOTAL + 1)):
        errors.append(f"README should number problems 1 to {TOTAL} exactly once; found {len(numbers)} rows")

    logs_dir = root / "logs"
    if logs_dir.is_dir():
        for p in sorted(logs_dir.glob("*.md")):
            rel = f"logs/{p.name}"
            if p.name != "TEMPLATE.md" and rel not in linked:
                errors.append(f"{rel} is not linked from the README")

    cm = COUNT_RE.search(readme.read_text(encoding="utf-8"))
    if not cm:
        errors.append("README is missing the '**Solved: N / 75**' line")
    else:
        if int(cm.group(1)) != solved or int(cm.group(2)) != TOTAL:
            errors.append(f"solved count says {cm.group(1)} / {cm.group(2)} but {solved} / {TOTAL} rows are solved")
    return errors


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    errors = check(root)
    for e in errors:
        print(f"error: {e}")
    if not errors:
        print("progress OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
