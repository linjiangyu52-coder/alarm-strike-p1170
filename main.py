#!/usr/bin/env python3
"""Ceasefire Terms.

Entry for make.fun's "Your Alarm Clock Went on Strike - One-Sentence
Excuse": writes the alarm clock's one-sentence excuse to
/output/entry.txt.

The clock's grievance is not the snooze button, the battery or a day
off: it is the left slipper that has hit it at 6:30 three mornings
running, and its strike terms are a ceasefire — it will ring again
only for someone who gets up unarmed.
"""

import os

EXCUSE = (
    "Your left slipper has hit me at 6:30 three mornings running, "
    "so I now ring only for people who get up unarmed."
)


def check(text):
    """Gate-shaped self-check: one sentence, 1-280 characters."""
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1..280"
    assert text.strip() == text and text, "blank or padded text"
    assert text.endswith("."), "sentence must end with a full stop"
    assert text.count(".") == 1, "exactly one sentence-ending full stop"
    assert "!" not in text and "?" not in text, "no extra sentence marks"
    assert "\n" not in text, "single line only"
    assert text.endswith("unarmed."), "punchline must land on the last word"
    return len(text.split())


def main():
    words = check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} characters ({words} words) to {path}")
    print(EXCUSE)
    print("all checks passed")


if __name__ == "__main__":
    main()
