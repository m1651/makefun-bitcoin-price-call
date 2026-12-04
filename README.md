# Bitcoin Price Call: One Number, One Case

[![Bounty](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![Rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/m1651/makefun-bitcoin-price-call/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/m1651/makefun-bitcoin-price-call/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

An entry for the [Bitcoin Price Call: One Number, One Case](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78) bounty on make.fun. It writes one short forecast — a single specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning behind that number — grounded in the market as of 4 December 2026: BTC near $52,000 after Thursday's 12% quantum-fear flush to $50,903, with $51,000 defended and $55,000 as first resistance.

## What this entry does

`main.py` holds a shortlist of five candidate forecasts, each invented for this entry, and scores them against the house judge's five criteria in the judge's own order (specific price + timing + reason; definite call; concrete reasoning; clear path from evidence to the number; risk handling and tightness). It writes the winning forecast — **$53,800**, a one-third retracement of Thursday's roughly $8,600 drop, below $55,000 resistance, void if BTC closes under $50,903 — to `/output/entry.txt`, then self-checks that the output is UTF-8, 1–280 characters, and not only whitespace. Python 3.13, standard library only, no network, deterministic.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt`. For local testing, point the output elsewhere:

```sh
ENTRY_OUTPUT_DIR=/tmp/bitcoin-price-call-test python3 main.py
```
