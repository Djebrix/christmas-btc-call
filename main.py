# SPDX-License-Identifier: MIT
"""Christmas Day Bitcoin Call entry.

Writes one short Bitcoin outlook ending with a Christmas Day 2026
price call, range and confidence, to entry.txt inside
$ENTRY_OUTPUT_DIR (default /output). Stdlib only, no network,
deterministic.
"""

import os

CALL = """Bitcoin trades near $90,000 in early December 2026, down from its October peak above $126,000, with spot ETF flows net negative for three straight weeks and funding rates flat: the market is de-risking, not capitulating. The drivers into Christmas are ETF flows (November saw about $1.2B of outflows), year-end tax-loss selling, and the Fed's December rate decision. Against that, exchange balances sit near multi-year lows and long-term holders have not sold into the dip, so supply stays tight into the holidays. Call: BTC closes Christmas Day 2026 at $95,000, range $88,000-$102,000, confidence 55%. Wrong if: spot ETFs print two straight weeks of inflows above $500M and BTC reclaims $100,000 before 20 December."""

assert 1 <= len(CALL) <= 800, "call must be 1-800 characters"
assert CALL.strip(), "call must not be only whitespace"
assert "Christmas Day 2026" in CALL, "call must name Christmas Day 2026"
assert "$95,000" in CALL and "confidence 55%" in CALL, "call must commit to a price and a confidence"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
