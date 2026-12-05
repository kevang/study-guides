"""
Upload transactions to S3 in partitions.

Input: data/transactions_clean.json — a JSON array of clean transactions,
each with a timestamp.

Write upload_to_s3(records, bucket, prefix, s3_client) so it:
  - partitions records by date into Hive-style keys:
    {prefix}/dt=YYYY-MM-DD/part-0001.jsonl
  - writes newline-delimited JSON
  - retries transient S3 errors with exponential backoff and jitter
  - verifies each uploaded object's size
  - logs attempts and failures
  - returns the written keys

The client is passed in so the function runs against mock S3. Use moto's
mock_aws context manager for local runs.
"""
import json
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "transactions_clean.json"


def upload_to_s3(records, bucket, prefix, s3_client):
    raise NotImplementedError


if __name__ == "__main__":
    with open(DATA_PATH) as f:
        records = json.load(f)

    print(f"Loaded {len(records)} records to upload.")

    # Your implementation here.
    pass
