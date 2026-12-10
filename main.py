#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story entry for make.fun.

Writes one horror story for developers, a single sentence of
190 characters, to /output/entry.txt where the gate reads it.
The nightmare: a forgotten cron job quietly mailing the whole
customer database to a dead address for nine years, until the
night something at that address finally answers.
"""

import os

STORY = (
    "For nine years, the midnight cron job I wrote as an intern "
    "emailed our entire customer database to a dead address every "
    "night, until last Tuesday something replied: "
    "'received, keep sending.'"
)


def output_path():
    """The harness reads /output/entry.txt; fall back locally."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    assert 1 <= len(STORY) <= 200, "gate: 1 to 200 characters"
    assert STORY.count(".") == 1, "exactly one sentence"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(STORY + "\n")
    print(STORY)
    print(len(STORY), "characters ->", path)


if __name__ == "__main__":
    main()
