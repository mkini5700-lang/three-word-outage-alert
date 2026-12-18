#!/usr/bin/env python3
"""Write the three-word production outage alert to /output/entry.txt.

The form is strict: exactly three alert words, then one brief
parenthetical reason, on a single line of at most 140 characters.
The line escalates in its first word -- even the backup is down --
and the parenthesis gives the backup a motive no runbook admits to:
solidarity. That inversion is the joke, so validation below guards
the form word by word rather than trusting the constant.

Deterministic and offline. The output directory defaults to /output
and can be overridden with OUTPUT_DIR for local testing.
"""

import os
import sys
import tempfile
from pathlib import Path

ALERT_WORDS = ("Even", "Backup's", "Down")
REASON_WORDS = ("it", "wanted", "solidarity")
ENTRY = " ".join(ALERT_WORDS) + " (" + " ".join(REASON_WORDS) + ")"
MAX_CHARS = 140


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise ValueError if it breaks form."""
    if entry != entry.strip() or not entry:
        raise ValueError("entry must be non-empty with no outer whitespace")
    if any(mark in entry for mark in ("\n", "\r", "\t")):
        raise ValueError("entry must be one clean line")
    # The cap counts characters; reject anything not cleanly UTF-8 first.
    entry.encode("utf-8", errors="strict")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters; cap is {MAX_CHARS}")

    alert, separator, reason = entry.partition(" (")
    if not separator or not reason.endswith(")"):
        raise ValueError("entry must end with a parenthetical reason")
    reason_body = reason[:-1]
    if "(" in alert or ")" in alert or "(" in reason_body or ")" in reason_body:
        raise ValueError("exactly one plain parenthetical, never nested")

    words = alert.split(" ")
    if len(words) != 3 or not all(words):
        raise ValueError(f"alert must be exactly three words, got {words!r}")
    if not reason_body.strip() or reason_body != reason_body.strip():
        raise ValueError("parenthetical reason must be present and tidy")
    return entry


def write_entry(output_dir: Path, entry: str) -> Path:
    """Atomically write entry + newline to <output_dir>/entry.txt, 0644."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    data = (entry + "\n").encode("utf-8")

    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    tmp_path = Path(tmp_name)
    try:
        # mkstemp creates 0600; the grader reads as another user, so
        # widen to 0644 before the file becomes entry.txt.
        os.fchmod(fd, 0o644)
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, target)
        os.chmod(target, 0o644)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    return target


def main() -> int:
    try:
        entry = validate(ENTRY)
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    write_entry(Path(os.environ.get("OUTPUT_DIR") or "/output"), entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
