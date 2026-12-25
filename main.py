#!/usr/bin/env python3
"""Write a two-line image-prompt entry to /output/entry.txt.

Line 1 is a reusable image-generation prompt template (swap in any
subject for ``[subject]``); line 2 names the one concrete visual
detail the prompt forces. The competition gate requires the whole
file to be 1-140 UTF-8 characters, so validation enforces that total
as well as the 140-character limit on line 1 alone.
"""

import os
import re
import sys

LINE_1 = (
    "[subject] off-center, left window light, plain backdrop, "
    "hand with chipped thumbnail reaching in"
)
LINE_2 = "Forces: a hand with a chipped thumbnail."

# Generic quality words the prompt must avoid.
BANNED = (
    "stunning",
    "beautiful",
    "realistic",
    "8k",
    "4k",
    "ultra",
    "masterpiece",
    "high quality",
    "photorealistic",
    "hyper-detailed",
    "breathtaking",
    "gorgeous",
    "amazing",
    "perfect",
)


def build_entry() -> str:
    """Return the validated two-line entry text (trailing newline)."""
    lines = [LINE_1, LINE_2]
    for line in lines:
        if not line.strip():
            raise ValueError("entry lines must not be blank")
        if "\n" in line or "\r" in line:
            raise ValueError("each entry line must be a single line")
    if len(LINE_1) > 140:
        raise ValueError(f"line 1 is {len(LINE_1)} chars, limit is 140")
    lowered = LINE_1.lower()
    for word in BANNED:
        if re.search(rf"\b{re.escape(word)}\b", lowered):
            raise ValueError(f"line 1 contains generic quality word: {word}")
    # Line 2 must name a detail the prompt actually forces: every
    # content word after "Forces:" (minus articles) must occur in line 1.
    if not LINE_2.startswith("Forces:"):
        raise ValueError("line 2 must start with 'Forces:'")
    detail_words = [
        w for w in re.findall(r"[a-z]+", LINE_2.lower().removeprefix("forces:"))
        if w not in ("a", "an", "the", "with")
    ]
    missing = [w for w in detail_words if not re.search(rf"\b{w}\b", lowered)]
    if missing:
        raise ValueError(f"line 2 detail not forced by line 1: {missing}")
    text = "\n".join(lines) + "\n"
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, gate limit is 1-140")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def write_entry(text: str) -> str:
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    for path in ("/output/entry.txt", os.path.join(".", "output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    try:
        text = build_entry()
        path = write_entry(text)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
