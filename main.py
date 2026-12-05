#!/usr/bin/env python3
"""past-self-trade — make.fun bounty entry.

Writes one line to /output/entry.txt for the bounty
"One Line to Your Past Self Before That Trade"
(u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966).

Gate: /output/entry.txt must be UTF-8 text of 1-280 characters,
exactly ONE line, no explanation.
"""

import os

ENTRY = "Past me, don't put $3,000 on $PEPE at 0.000014 — by Friday it's 0.000006 and you're calling it a long-term hold."


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 280, f"entry length {len(line)} outside 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
