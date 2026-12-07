#!/usr/bin/env python3
"""Write the Christmas Day Bitcoin Call entry to output/entry.txt.

No network, no input, no randomness: the same text every run.
"""
import os

ENTRY = (
    "Bitcoin trades near $46,800 on 7 December, up 6-8% after a weekend "
    "washout to $40,953, its lowest since January 2024. Down 39% in 30 days, "
    "47% this year. The sell-off came from fear AI could break encryption "
    "(Reuters, 7 Dec) plus risk-off selling, not a network failure.\n"
    "\n"
    "Three drivers decide the next 18 days. First, the encryption scare: a "
    "narrative shock, not a demonstrated break of ECDSA, so panic should fade "
    "without a credible exploit. Second, thin year-end liquidity amplifies "
    "moves both ways. Third, ETF flows: renewed spot demand after a 39% "
    "monthly drop confirms a bottom; continued outflows do not.\n"
    "\n"
    "Christmas Day call: $52,000, range $45,000-$57,000, confidence 55%. "
    "Wrong if BTC breaks below $40,953 on heavy ETF outflows, or the "
    "encryption threat is credibly demonstrated."
)

# The competition gate caps the entry at 800 characters.
ENTRY_MAX_CHARS = 800


def main():
    # Self-check the competition gate before writing: UTF-8 text,
    # 1-800 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= ENTRY_MAX_CHARS, "entry must be 1-800 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The judge brief requires one Christmas Day price call with a range
    # and a stated confidence, plus what would prove it wrong.
    assert "Christmas Day call: $52,000" in ENTRY, "entry must state the headline call"
    assert "range $45,000-$57,000" in ENTRY, "entry must state the range"
    assert "confidence 55%" in ENTRY, "entry must state confidence"
    assert "Wrong if" in ENTRY, "entry must state what would prove it wrong"
    assert "$40,953" in ENTRY, "entry must anchor on the verified weekend low"
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
