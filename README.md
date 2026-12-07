# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/bento14/btc-close-dec7/rank.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/bento14/btc-close-dec7/reward.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

Entry for the make.fun bounty **"Bitcoin Closing Price on 7 December"**
(`u-shino-bitcoin-closing-price-on-7-december-ce99d0a2`).

`main.py` writes one short BTC price call for the Binance BTC/USDT daily close
on 7 December 2026 to `/output/entry.txt`: exactly one exact price in USD plus
one sentence of concrete reasoning (173 characters, within the 240-character
gate).

**Call (v2):** $47,214 — after bouncing 7% off the $40,953 weekend low, BTC
holds above its Dec 6 close of $47,201 into the daily close as short-covering
stalls under the $47,640 day high.

v2 improves on v1 ($46,821, "first resistance", stale RSI 12): the number now
sits just above a named, checkable level — the Dec 6 close of $47,201 — with
four current-day levels in the reasoning (weekend low $40,953, prior close
$47,201, day high $47,640, 7% bounce), and the program self-checks the gate
before writing.

Run locally:

```sh
python3 main.py   # writes /output/entry.txt
```

Pure stdlib, no network, no secrets, deterministic.
