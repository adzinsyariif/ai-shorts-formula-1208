#!/usr/bin/env python3
"""AI Shorts Formula entry for make.fun bounty
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

Writes exactly one text (the formula, 1-280 chars, no trailing
newline) to /output/entry.txt, falling back to
<script-dir>/output/entry.txt when /output does not exist.
Python stdlib only, no network, no local-only assets.
"""

import os

# WINNER (280 chars) — revision 2, the shipped formula. Takes D's hook
# (close-up frame + the loop asked as a question, 'how much?') and the
# full caption set (karaoke = word-by-word, Anton 62pt white, low, $/times
# yellow = proof). Cost: the final beat drops "now" — the balance shown
# at 24-30s is definitionally current — and 'tonight' carries tomorrow's
# question. See STRATEGY.md for the full head-to-head.
FORMULA = (
    "AI SHORTS \u226460s HOOK 0-2s alarm 06:00 CU VO 'AI farmed overnight', "
    "bal\u2191=loop 'how much?' CAPS karaoke Anton 62pt white low, $/times yellow=proof. "
    "BEATS 3-15 02:00/03:30/05:00 1ea, 16 rehook 'broke', 17-23 fail, "
    "24-30 bal 'tonight' Pika+CapCut+11Labs 9:16 "
    "SERIES same locks+new loop"
)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
