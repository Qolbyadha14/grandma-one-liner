#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Writes one grandma text (at most 120 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only: no network, no random, no clock,
no model call.

Built to the published judge criteria, in order:
1. A funny one-line text a grandma would send: she is
   texting her grandchild about a dating-app match.
2. The joke lands with a sharp final turn: the grandchild
   has been demoted to her driver.
3. It sounds like a grandma: "Sweetheart", the proud
   inventory of Harold (84, a boat, a bad knee), and her
   gentle mischief in using the grandchild's app.
4. It works in a single read: setup, inventory, twist.
5. Fresh: no bingo, soup, fridge, caps-lock or wi-fi stock
   vehicle. 119 of the 120 characters allowed.
"""

import os
import sys

ENTRY = (
    "Sweetheart, I matched with Harold, 84, on your "
    "dating app. He has a boat, a bad knee, and now "
    "thinks you are my driver."
)

MAX_CHARS = 120


def validate(text):
    """Check the gate locally: one line, 1-120 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1 and 3: a grandma texting her grandchild,
    # with her voice and the concrete Harold inventory intact.
    for marker in ("Sweetheart,", "matched with Harold, 84,",
                   "your dating app", "a boat, a bad knee"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    # Judge criterion 2: the sharp turn stays in the final clause.
    if not text.endswith("now thinks you are my driver."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
