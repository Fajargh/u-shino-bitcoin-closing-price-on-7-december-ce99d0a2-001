#!/usr/bin/env python3
"""Write one exact Bitcoin price call for the 7 December 2026 Binance
BTC/USDT daily close to /output/entry.txt."""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $45,503, reclaiming the open of the Dec 5 "
    "capitulation candle after buyers defend the 41,500 wick low "
    "and shorts cover into the weekend."
)

# Grounding (Binance US public API, 2026-12-06 ~03:45 WIB):
# BTC $43,148.54 now; Dec 3 close $52,857.92, Dec 4 close $45,499.68
# with a $41,500.79 wick low; Dec 5 candle opened $45,502.96 and
# wicked to $40,842.81. $45,503 is the Dec 5 open to the dollar:
# the level a reclaim of the capitulation candle must take back.


def main() -> None:
    # The gate requires 1-240 UTF-8 characters; enforce it before writing.
    assert 1 <= len(ENTRY_TEXT) <= 240, len(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
