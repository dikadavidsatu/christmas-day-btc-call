#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — a tight, evidence-based BTC outlook.

Writes one short English analysis to /output/entry.txt, ending with a
single Christmas Day 2026 price call: a point estimate, a range, and a
stated confidence. The numbers below are grounded in market data as of
7 December 2026 (see the comments): BTC near $47,700 after a ~23%
weekly slide and a weekend low of $40,953.

No network access, no secrets, no randomness: the output is fully
deterministic so the grader can reproduce it exactly.
"""

import os
import sys

# ---------------------------------------------------------------------------
# The entry text. Grounded in real market data as of 7 December 2026:
#   * BTC ~$47,700 (CoinDesk/Coinbase, 7 Dec 2026), up ~8% on the day
#     after touching $40,953 over the weekend — lowest since Jan 2024.
#   * Worst week since June 2022: roughly -23% on the week.
#   * US spot BTC ETFs: record $6.2bn outflows in November, then $536m
#     more on 4 December alone (BlackRock IBIT -$528m).
#   * Fed meets 8-9 Dec; a 25bp hike is ~99% priced (CME FedWatch);
#     US 10-year yield above 5%.
#   * Crypto Fear & Greed Index at 12 — extreme fear. AI/quantum
#     encryption worries added to the weekend selling (Reuters).
#   * Key technical levels: $49,387 weekly pivot above, $42,900 area
#     (7-day low) below.
# ---------------------------------------------------------------------------
ENTRY = (
    "Bitcoin trades near $47,700 on 7 December, up ~8% on the day but "
    "still down ~23% on the week after touching $40,953, its lowest "
    "since January 2024. The damage is macro, not crypto-native: US "
    "spot ETFs lost a record $6.2bn in November and $536m more on "
    "4 December, the 10-year yield is above 5%, and the Fed is ~99% "
    "priced to hike 25bp on 9 December. Fear is extreme (index 12).\n"
    "\n"
    "Three things decide Christmas Day: whether ETF outflows stop after "
    "the Fed decision, whether BTC reclaims the $49,400 weekly pivot, "
    "and whether dip-buying beats year-end tax-loss selling. The hike "
    "is priced in, so a relief bounce is the base case — but the broken "
    "trend and ETF bleeding cap how far it runs.\n"
    "\n"
    "Call: $48,000 on Christmas Day 2026, range $42,000-$54,000. "
    "Confidence: 55%."
)

MAX_CHARS = 800


def main() -> int:
    text = ENTRY.strip() + "\n"
    if not (1 <= len(text.strip()) <= MAX_CHARS):
        print(
            f"entry length {len(text.strip())} outside 1-{MAX_CHARS} chars",
            file=sys.stderr,
        )
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {out_path} ({len(text.strip())} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
