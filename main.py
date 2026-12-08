"""The Daily Solana Research Formula.

Writes a practical daily Solana research + alerting workflow formula to
/output/entry.txt. Gate: 1-600 UTF-8 characters.
"""

import os

FORMULA = (
    "Daily 07:00 UTC. 1) Pull SOL price/volume (CoinGecko), on-chain tx, fees, "
    "TVL (Helius, Dune), sentiment (LunarCrush, X). 2) Score each token: "
    "momentum, volume >2x its 7d average, whale moves >$100k, dev activity. "
    "3) Alert only if score >=7/10 AND 2+ signals agree: Telegram bot to "
    "#sol-alerts; dedupe by token+signal for 24h; max 5 alerts/day. 4) Log every "
    "signal to SQLite; backtest weekly vs price. Fail-safe: API timeout retries "
    "3x, then fall back to cached data flagged STALE; never alert on stale data. "
    "Cost cap <$5/day in API spend. Quiet day: log ALL QUIET, never force an alert."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text.encode("utf-8")) <= 600, "formula out of gate range"
    assert text.strip(), "formula must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
