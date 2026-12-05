"""
Spark: velocity fraud detection.

Inputs:
  data/input/transactions.parquet  transaction_id, account_id, amount, timestamp
  data/input/accounts_reference.csv  account_id, account_holder_name, account_type

Flag accounts with three or more transactions over 500 within any rolling
10-minute window. Join flagged transactions to the reference table with a
broadcast join and print account_id, account_holder_name, transaction_id,
timestamp and the window count.
"""
from pathlib import Path
from pyspark.sql import SparkSession

TRANSACTIONS_PATH = str(Path(__file__).parent / "data" / "input" / "transactions.parquet")
ACCOUNTS_REF_PATH = str(Path(__file__).parent / "data" / "input" / "accounts_reference.csv")

if __name__ == "__main__":
    spark = (
        SparkSession.builder
        .appName("VelocityFraud")
        .master("local[*]")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("WARN")

    # Your implementation here.

    spark.stop()
