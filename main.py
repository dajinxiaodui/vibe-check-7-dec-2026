#!/usr/bin/env python3
"""Vibe Check entry: writes one funny, specific line naming the vibe
this codebase gives off, to /output/entry.txt."""

import os

ENTRY = (
    "My codebase has the vibe of a 2 a.m. repo where every commit just says "
    "'fix', the README brags about a badge it never earned, and main.py still "
    "apologizes in a first-draft comment."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text == text.splitlines()[0], "entry must be a single line"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "round-trip mismatch"
    print(f"Wrote {len(text)} chars to {path}")
    print(text)


if __name__ == "__main__":
    main()
