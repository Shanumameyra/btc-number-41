#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty
u-clever-harbor-75-call-the-bitcoin-number-858dd2c2

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt. Pure Python stdlib, fully deterministic: the call and
its reasoning are hard-coded from offline research done at build time
(no network, no model download, no API call at grading time).

Research basis (6 Dec 2026, ~04:00 UTC):
- BTC ~$44,162 (Binance, Finnhub snapshot 03:52 UTC), after closing
  5 Dec at $45,028 and printing a $40,833 low the same day.
- Seven-day fall about -27% (1 Dec close $59,696 -> ~$44,162);
  November closed -23%, worst month since June 2022, with record
  $5.78B of US spot-ETF outflows.
- Offline RSI on the recent closes is deeply oversold (near 1 on the
  sparse close series; every recent close down except one small up day),
  and price already bounced +8.2% off the $40,833 low, breaking back
  above $44,000 intraday. The $43,000 level was defended twice: the
  5 Dec close printed near $43,079 and the 6 Dec open near $43,078.
- Call: a relief bounce reclaims the $45,500 former support (4 Dec
  close / 5 Dec open) and extends ~5% from here to $46,500 by
  00:00 UTC 8 Dec 2026.
"""

import os
import sys

# The single forecast line: one definite number for 00:00 UTC on
# 8 December 2026 plus one sentence of causal reasoning.
ENTRY_TEXT = (
    "Bitcoin: $46,500 at 00:00 UTC on 8 December 2026. "
    "After a 27% seven-day crash to a $40,833 low on 5 December, "
    "RSI is deeply oversold and buyers defended $43,000 twice, "
    "so a relief bounce reclaims the $45,500 former support and "
    "extends toward $46,500."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside gate 1-280", file=sys.stderr)
        return 1
    try:
        parent = os.path.dirname(OUTPUT_PATH)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
    except OSError as exc:
        # The grading sandbox may mount /output read-only or pre-write
        # the file; fail cleanly with a message instead of a traceback.
        print(f"cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
