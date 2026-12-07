"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes a short, evidence-based Bitcoin outlook to /output/entry.txt:
where BTC stands now, the drivers that matter into the end of 2026,
and one Christmas Day 2026 price call with a range and a stated
confidence. Entry is kept well under the 800-character gate.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,126 on 7 Dec 2026: up 6.9% in 24h, but down "
    "38% in 30 days and 63% below its $126,080 all-time high of 6 Oct "
    "2025. The 2-4 Dec rout began with an NSA/CISA advisory urging faster "
    "post-quantum migration: BTC fell 11.8% on 3 Dec, $2-2.8bn of "
    "leveraged longs were liquidated in 24h, and US spot ETFs lost $715.6m "
    "on 3 Dec and $535.7m on 4 Dec after a record $6.2bn November "
    "outflow. Realised losses hit ~$4bn on 3 Dec, above the June 2022 "
    "peak, and price sits below the ~$52,800 realised price, first time in "
    "2 years. The 9 Dec Fed decision is the next catalyst; ETF flows must "
    "turn before a durable bottom. Christmas Day call: $52,000, range "
    "$44,000-$58,000, confidence 55%. What changes it: ETF inflows plus a "
    "dovish Fed lift the range; below the $40,900 low, $39,400 reopens."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
