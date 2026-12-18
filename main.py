#!/usr/bin/env python3
"""Emit one three-word production outage alert, with its reason.

The contest form is strict: exactly three words of alert, then a brief
parenthetical reason, all on a single line of at most 140 characters.
The winning line escalates the disaster in its first word -- even the
backup is down -- and the parenthesis gives the backup a motive no
runbook would admit to: solidarity.

Output goes to ``entry.txt`` inside ``OUTPUT_DIR`` (default ``/output``),
written atomically via a temporary file in the same directory, replaced
into place with mode 0644 so a reader never sees a half-written alert.
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

ALERT_WORDS = ("Even", "Backup's", "Down")
REASON = "it wanted solidarity"
ENTRY = f"{' '.join(ALERT_WORDS)} ({REASON})"
CHARACTER_CAP = 140
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def check_form(entry: str) -> list[str]:
    """Return every way ``entry`` breaks the contest form (empty = valid)."""
    problems: list[str] = []

    if not entry.strip():
        problems.append("entry is empty or only whitespace")
    if entry != entry.strip():
        problems.append("entry has leading or trailing whitespace")
    if any(mark in entry for mark in ("\n", "\r", "\t")):
        problems.append("entry is not a single clean line")
    if len(entry) > CHARACTER_CAP:
        problems.append(f"entry is {len(entry)} characters; cap is {CHARACTER_CAP}")

    alert, separator, reason = entry.partition(" (")
    if not separator:
        problems.append("entry has no parenthetical reason")
        return problems
    if not reason.endswith(")"):
        problems.append("parenthetical reason does not close the line")
        reason_body = reason
    else:
        reason_body = reason[:-1]

    words = alert.split(" ")
    if len(words) != 3 or not all(words):
        problems.append(f"alert must be exactly three words, got {words!r}")
    if "(" in alert or ")" in alert:
        problems.append("alert words must not contain parentheses")
    if not reason_body.strip():
        problems.append("parenthetical reason is empty")
    if "(" in reason_body or ")" in reason_body:
        problems.append("reason must be one plain parenthetical, not nested")
    return problems


def write_atomically(directory: Path, text: str) -> Path:
    """Write ``text`` to ``directory/entry.txt`` atomically, mode 0644."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_FILENAME
    fd, staging_name = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".staging"
    )
    staging = Path(staging_name)
    try:
        os.fchmod(fd, OUTPUT_MODE)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(staging, target)
    except BaseException:
        staging.unlink(missing_ok=True)
        raise
    return target


def main() -> int:
    problems = check_form(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    write_atomically(output_dir, ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
