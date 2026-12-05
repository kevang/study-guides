"""
Trade normalization to USD.

Inputs:
  data/trades.csv    trade_id, account_id, trade_date, symbol, side, quantity, amount, currency
  data/fx_rates.csv  currency, rate_date, rate_to_usd
Both files contain malformed rows and duplicates.

Parse and validate the trades, keep the latest row per trade_id, and convert
each amount to USD using the latest rate on or before its trade date. Report
valid trades, rejected rows by reason, USD totals per account, and the top
symbols by USD volume.

Rules:
  - trade_id, account_id, symbol must be non-empty after stripping.
  - trade_date must parse to a date.
  - side must be BUY or SELL.
  - quantity must be a positive integer.
  - amount must parse as a non-zero Decimal; strip currency symbols and commas,
    and treat parentheses as negative.
  - currency must be USD, EUR, GBP or JPY.
  - For duplicate currency + rate_date rows, the last row wins.
  - A trade with no eligible rate is rejected.

Use Decimal for money and rates. Print the summary.
"""
from pathlib import Path

TRADES_PATH = Path(__file__).parent / "data" / "trades.csv"
FX_RATES_PATH = Path(__file__).parent / "data" / "fx_rates.csv"


if __name__ == "__main__":
    # Your implementation here.
    pass
