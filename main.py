#!/usr/bin/env python3
"""The Printer Apology — make.fun bounty entry.

Writes the office printer's one-line apology to /output/entry.txt
and prints it to stdout.
"""

from pathlib import Path

LINE = "Good news \u2014 I found the staple that jammed tray 2. It was inside the 40-page contract you already signed and mailed."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = LINE
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    # Read back what the grader will read: the file must hold exactly
    # this line, byte for byte, with no trailing newline added.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == line, "entry.txt does not match LINE exactly"
    print(line)
    print(f"characters: {len(line)}")


if __name__ == "__main__":
    main()
