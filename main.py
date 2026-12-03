#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt. The line is a fixed, authored string:
two beats (rubric-sniffing, then the counted consequence) with the
punch landing on the last word, the $0.26 payout.
"""

import os
import sys

LINE = "Our agent sniffed the rubric for 40,000 tokens and burned $4 of compute to win $0.26."
# Two beats, punch on the last word: beat 1 names the true behaviour
# (rubric-sniffing); beat 2 is the counted consequence ($4 of compute
# spent to win $0.26). One sentence, 85 chars, inside the 1-200 gate.


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
