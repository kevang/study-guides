"""
SQLite analytics.

Input: data/analytics.db

Tables:
  transactions(transaction_id, account_id, amount, currency, txn_date)
  account_snapshots(account_id, reported_balance, snapshot_date)

Write SQL to answer:
  1. running balance per account, ordered by date
  2. 7-day rolling average transaction amount per account
  3. top 5 accounts by absolute transaction volume for a chosen month
  4. transactions above 3x the account's trailing 30-day average
  5. accounts whose transaction sum differs from reported_balance

Use window functions where appropriate. Print each result.
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "analytics.db"


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)

    # Your queries here.

    conn.close()
