"""
Load daily transactions into SQLite.

Input: data/daily_transactions.csv — transaction_id, account_id, amount,
currency, txn_date. Some rows are malformed and one transaction_id repeats
with a different amount.

Create a SQLite schema of your choice in data/transactions.db. Load the CSV in
one transaction, creating accounts as needed. Running the script again must
leave the database unchanged; treat the repeated transaction_id as an upsert.
Skip malformed rows and log why.

Print inserted, updated and skipped counts for two consecutive runs.
"""
from pathlib import Path

CSV_PATH = Path(__file__).parent / "data" / "daily_transactions.csv"
DB_PATH = Path(__file__).parent / "data" / "transactions.db"


def load_transactions(csv_path, db_path):
    raise NotImplementedError


if __name__ == "__main__":
    result1 = load_transactions(CSV_PATH, DB_PATH)
    print("Run 1:", result1)
    result2 = load_transactions(CSV_PATH, DB_PATH)
    print("Run 2:", result2)
