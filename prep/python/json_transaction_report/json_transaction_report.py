"""
Transaction reporting from JSON.

Input: data/transactions.json — a JSON array of transaction objects with
transaction_id, account_id, amount, currency, timestamp, merchant, status.
Some records are incomplete or invalid.

Load the file, discard invalid transactions, and report:
  - settled spend per currency
  - the account with the highest settled spend
  - merchants ranked by settled spend, highest first
  - the largest settled transaction

A transaction is valid when transaction_id, account_id and merchant are
non-empty, status is "settled", amount parses as a positive Decimal, and
timestamp is ISO-8601.

Use Decimal for money. Print the report.
"""
from decimal import Decimal
from pathlib import Path
import json

DATA_PATH = Path(__file__).parent / "data" / "transactions.json"


if __name__ == "__main__":
    # Your implementation here.
    pass
