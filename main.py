#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — entry program.

Writes one original line of advice for someone starting over to
/output/entry.txt. The line is a single sentence, in plain words, that a
person beginning again can act on today.

The line: reassurance first, then one concrete action with a time on it.
A fresh start fails when people try to become someone else overnight;
it works when the same person does one thing differently, starting
before breakfast. No journeys, no chapters, no silver linings.

Deterministic: the same bytes on every run. No randomness, no clock,
no network, no input.
"""

import os
import sys

LINE = "A fresh start isn't a new you — it's the same you, doing one thing differently before breakfast."


def validate(line: str) -> None:
    """Gate: one line, 1-120 characters, not only whitespace."""
    if not (1 <= len(line) <= 120):
        raise ValueError(f"line is {len(line)} chars, gate needs 1-120")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no surrounding space")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def verify_written(path: str, expected: str) -> None:
    """Read back what was written and prove it is byte-identical to LINE."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    if on_disk != expected:
        raise ValueError("entry.txt on disk does not match LINE")


def report(path: str, line: str) -> None:
    """Print the entry's own measurements so a run shows its gate numbers."""
    chars = len(line)
    byte_count = len(line.encode("utf-8"))
    words = len(line.split())
    print(f"line: {line}")
    print(f"chars: {chars} (gate 1-120), bytes: {byte_count}, words: {words}")
    print(f"file: {path}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_written(path, LINE)
    report(path, LINE)
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
