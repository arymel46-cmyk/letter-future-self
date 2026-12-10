#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to the writer's future self about a single crypto
lesson — the night the writer kept holding a losing coin because making the
loss real hurt more than watching it grow — to /output/entry.txt.

Gate (from the official kit): UTF-8 text, 1-500 characters, not only
whitespace. The letter is 489 characters and 96 words — one moment, one
lesson, one promise, in the form of a letter, not an essay.
"""

import os
import sys

LETTER = (
    "Dear me,\n"
    "\n"
    "Remember the night you sat up at 2 a.m., staring at the coin you'd "
    "bought at $61,000, now half that, refreshing a chart that only fell? "
    "You called it conviction. It wasn't. You just couldn't stand making "
    "the loss real.\n"
    "\n"
    "The market never knew what you paid. It never cared. Holding on "
    "didn't make you brave \u2014 it made the loss bigger.\n"
    "\n"
    "So now, before I buy, I write down the price where I walk away \u2014 "
    "and when it gets there, I walk away.\n"
    "\n"
    "Don't pay for the same lesson twice.\n"
    "\n"
    "\u2014 Me"
)


def _check(text):
    if not text or not text.strip():
        raise SystemExit("entry must not be blank")
    if not (1 <= len(text) <= 500):
        raise SystemExit(f"entry must be 1-500 characters, got {len(text)}")
    text.encode("utf-8")


def main():
    _check(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    print(f"wrote {len(LETTER)} characters to {path}")


if __name__ == "__main__":
    main()
