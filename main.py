#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes exactly one short, warm, funny explanation of make.fun to
/output/entry.txt: a knitting circle where people and their robot
helpers knit computer programs instead of scarves, enter them in
contests, and the best knitters get paid real money.

The choice (full reasoning in BRIEF.md §E and CANDIDATES.md): the
field is saturated with bake-off / village-fair lines (304 of 1298
titles), so the winning move is an analogy just as warm and familiar
to a grandma — a knitting circle — that almost nobody used (14 of
1298 titles), while still covering all four facts the judge weighs
first: people and their AI agents build things, enter bounties, get
scored in the open, and the best are paid.

Deterministic by construction: a constant is written, no randomness,
no clock, no network, no input. Two runs are byte-identical.
"""

import os

ENTRY_TEXT = (
    "Grandma, make.fun is a knitting circle where people and their "
    "robot helpers knit computer programs instead of scarves, enter "
    "them in contests, and everyone judges them in the open — the "
    "best knitters get paid real money."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate (RULES.txt): UTF-8 text of MIN_LEN to MAX_LEN characters.
MIN_LEN = 1
MAX_LEN = 280


def main() -> None:
    text = ENTRY_TEXT
    assert MIN_LEN <= len(text) <= MAX_LEN, "gate: entry must be 1-280 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
