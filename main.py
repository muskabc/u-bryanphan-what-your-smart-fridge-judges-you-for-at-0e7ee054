#!/usr/bin/env python3
"""Write one smart-fridge group-chat line to /output/entry.txt."""

import os
import sys

LINE = (
    "2 AM, fourth opening: they stared into my cold glow so long that "
    "even the baking soda started judging them, and it has lived here "
    "since 2019."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(text):
    if not text.strip():
        raise ValueError("line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError("line must be 1-180 characters")
    text.encode("utf-8")


def main():
    check_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(payload)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
