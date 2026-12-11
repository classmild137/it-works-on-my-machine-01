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

# The em-dash in the entry is U+2014 (3 bytes in UTF-8); len() below counts
# characters, not bytes, so it contributes 1 to the 145-char gate total.
ENTRY = "It works on my machine \u2014 my clock says yesterday, the cache is from March, and the only person who clicked the button twice was the CEO at 9 a.m."
MIN_CHARS = 1
MAX_CHARS = 200
# Sanity check: the excuse is one sentence of 30 words, no more, no less.
EXPECTED_WORDS = 30


def main():
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry must not start/end with whitespace"
    assert len(ENTRY.split()) == EXPECTED_WORDS, f"entry is {len(ENTRY.split())} words, expected {EXPECTED_WORDS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and re-check the gate on the bytes actually written.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert MIN_CHARS <= len(written) <= MAX_CHARS
    assert len(written.split()) == EXPECTED_WORDS


if __name__ == "__main__":
    main()
