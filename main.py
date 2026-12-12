#!/usr/bin/env python3
"""Write one funny line: the excuse the Wi-Fi router gave for dropping.

The line is fixed text, so every run writes byte-identical output.
It is spoken in the router's own voice, with concrete router detail:
too many connected devices (including a fridge) and the blinking
green light re-read as a cry for help. The twist is that the router
did not lose the internet at all -- it hid it on purpose.
"""

import os

LINE = (
    "I didn't lose the internet, I hid it: 31 devices were connected, "
    "including your fridge, and my blinking green light was me "
    "screaming in Morse code."
)


def check_line(line: str) -> None:
    """Guard the gate rules: one line, English text, 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")


def main() -> None:
    check_line(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Read back and confirm the bytes on disk are exactly the line.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != (LINE + "\n").encode("utf-8"):
        raise ValueError("entry.txt does not match the intended line")


if __name__ == "__main__":
    main()
