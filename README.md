# Call the Bitcoin Number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Shanumameyra/btc-number-41/rank.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Shanumameyra/btc-number-41/reward.svg)](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One Bitcoin price call for **00:00 UTC on 8 December 2026**, written by a
pure-Python-stdlib program for the make.fun bounty
[Call the Bitcoin Number](https://make.fun/competitions/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2).

## The call

> Bitcoin: $46,500 at 00:00 UTC on 8 December 2026. After a 27% seven-day
> crash to a $40,833 low on 5 December, RSI is deeply oversold and buyers
> defended $43,000 twice, so a relief bounce reclaims the $45,500 former
> support and extends toward $46,500.

## Why this number

Research done offline at build time (6 Dec 2026, ~04:00 UTC):

- BTC ~$44,162 (Binance snapshot 03:52 UTC), after closing 5 Dec at
  $45,028 and printing a $40,833 intraday low the same day.
- Seven-day fall about −27% (1 Dec close $59,696 → ~$44,162); November
  closed −23%, the worst month since June 2022, with a record $5.78B of
  US spot-ETF outflows.
- Offline RSI on the recent closes is deeply oversold, and price already
  bounced +8.2% off the $40,833 low, breaking back above $44,000
  intraday. The $43,000 level was defended twice (5 Dec close ≈$43,079,
  6 Dec open ≈$43,078).
- $46,500 is a ~5% relief bounce from here: it reclaims the $45,500
  former support (4 Dec close / 5 Dec open) and extends one leg further.

Being right is never scored in this bounty — the number is paired with a
specific, checkable causal chain instead of a guess.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $ENTRY_OUTPUT)
```

Deterministic: the call and its reasoning are hard-coded. No network, no
model download, no API call at grading time. Two runs produce byte-identical
output (sha256 `e436dc8c9b4bafc8ea7a5d25683449892a3ab46b12a4531f494bb8e996d1fee1`,
250 characters, inside the 1–280 gate).

## License

MIT — see [LICENSE](LICENSE).
