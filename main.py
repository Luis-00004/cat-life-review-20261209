#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices - Luis entry.

Writes exactly one line to /output/entry.txt (no trailing newline).
Python 3.13 stdlib only, no network, fully deterministic.
"""
from pathlib import Path

LINE = "You've burned through six of my nine lives on a job you hate, rent you can't afford, and a man who calls himself 'a project' — I'm keeping the last three."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line must be 1-199 chars, got {len(LINE)}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    read_back = OUTPUT.read_text(encoding="utf-8")
    assert read_back == LINE, "output does not match the line"


if __name__ == "__main__":
    main()
