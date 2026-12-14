"""Bitcoin Next Friday entry: one exact number, one concrete reason.

Research basis (Mon 14 Dec 2026, ~21:25 UTC):
- Spot BTC ~$46,500, down ~3% on the day and ~28% on the month.
- The Fed hiked 25bp to 4.00-4.25% on 9 Dec; November CPI (10 Dec)
  fell 0.1% m/m. The dated catalysts left before Friday 18 Dec are
  three central-bank hikes: ECB and Bank of England on Thu 17 Dec,
  Bank of Japan on Fri 18 Dec (to 1.50%, expected by all 70
  economists in the Reuters poll; ECB likewise unanimous).
- Positioning is washed out: Crypto Fear & Greed at 6 (extreme fear
  for 32 straight days), perp funding near zero (~0.001-0.006% per
  8h vs ~0.01% normal), open interest falling.
- Deribit's Fri 18 Dec weekly expiry carries ~$1.5B open interest
  with max pain at $51,000, about 9% above spot: a magnet, not a
  pin, so the call stops short of it at $48,750.
- US spot ETFs took in $571M over 7-11 Dec, snapping six outflow
  weeks, so the marginal flow has already turned.

The mechanism: unanimously priced hikes leave no hawkish surprise
to sell, so crowded fear with no leverage left squeezes toward the
expiry magnet. The gate takes UTF-8 text of 1 to 160 characters;
the program checks that itself and writes no trailing line end.
"""

import os

TEXT = (
    "BTC $48,750 on Fri Dec 18: ECB, BoE and BoJ hikes are fully "
    "priced, so Fear at 6 and near-zero funding squeeze price "
    "toward Deribit's $51,000 max pain."
)

assert 1 <= len(TEXT) <= 160 and TEXT.strip(), "text must be 1-160 non-blank chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = TEXT.encode("utf-8")
    assert 1 <= len(data) <= 160
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
