#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short BTC price call for the Binance BTC/USDT daily close on
7 December 2026 to /output/entry.txt: exactly one exact price in USD plus
one sentence of concrete reasoning. Pure stdlib, no network, no secrets,
deterministic output.
"""

import os

# Second pass: price and reason as separate constants so the call stays
# exactly one exact price plus one sentence, and the wording tightened
# ("off the $42,000 liquidation low" names the flush low the bounce starts
# from, instead of the vaguer "from the $42,000 low").
PRICE = "$46,821"
REASON = (
    "short-covering after the record $3.76B liquidation flush and an RSI "
    "of 12 lifts BTC off the $42,000 liquidation low to its first resistance."
)
ENTRY = f"{PRICE} \u2014 {REASON}"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
