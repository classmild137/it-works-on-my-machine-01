#!/usr/bin/env python3
"""Write the funniest 'It works on my machine' excuse to /output/entry.txt.

Bounty: "It Works on My Machine: One Line Excuse"
(u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016).

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. Deterministic: same line every run.

The joke: the excuse names the exact things that differed — a laptop
clock stuck on yesterday, a cache from March — and the exact person and
hour it broke in front of: the CEO, double-clicking at 9 a.m.
"""
import os

ENTRY = "It works on my machine \u2014 my clock says yesterday, the cache is from March, and the only person who clicked the button twice was the CEO at 9 a.m."
MAX_CHARS = 200


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry must not start/end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and re-check the gate on the bytes actually written.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS


if __name__ == "__main__":
    main()
