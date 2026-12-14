#!/usr/bin/env python3
"""Face-Down at Seven: one excuse in the alarm clock's own voice.

The clock did its job and rang at 7:00 sharp. The sleeper hit snooze
so hard the clock landed face-down, so the only time it can report
now is whatever time the carpet is. The program writes that one line,
with no trailing newline, to entry.txt in the output directory.
"""
import os
from pathlib import Path

LINE = (
    "I rang at 7:00 sharp; you hit snooze so hard I landed face-down, "
    "and now I only know what time the carpet is."
)
GATE = 200


def validate(line: str) -> None:
    """Hold the line to the bounty gate: one line, 1 to 200 characters."""
    if not 1 <= len(line) <= GATE:
        raise ValueError(f"line is {len(line)} characters, gate is {GATE}")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if not line.strip():
        raise ValueError("the excuse must not be only white space")


def output_dir() -> Path:
    """The harness names the output directory; locally it is ./out."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/{GATE} characters")


if __name__ == "__main__":
    main()
