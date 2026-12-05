"""
Spark: deduplicate transactions and aggregate monthly volume.

Input: data/input/*.json — newline-delimited transaction records with
transaction_id, account_id, amount, timestamp and ingestion_timestamp.
Ids repeat across files; keep the row with the latest ingestion_timestamp per
transaction_id.

Aggregate total amount and transaction count per account per month from
timestamp, then write Parquet partitioned by year and month to data/output/.
"""
from pathlib import Path
from pyspark.sql import SparkSession

INPUT_DIR = str(Path(__file__).parent / "data" / "input")
OUTPUT_DIR = str(Path(__file__).parent / "data" / "output")

if __name__ == "__main__":
    spark = (
        SparkSession.builder
        .appName("DedupMonthlyAggregation")
        .master("local[*]")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("WARN")

    df = spark.read.json(INPUT_DIR)

    # Your implementation here.

    spark.stop()
