# Data Engineering Interview Prep — Finance Domain

Practice exercises grouped by toolchain. Each folder has one script with a
short task docstring and its own `data/` directory. The data contains
deliberate edge cases.

## Layout

```
prep/
├── generate_data.py
├── requirements.txt
├── python/
│   ├── stdlib_pipeline_drill/        # 10-step data-cleaning warm-up
│   ├── json_transaction_report/      # JSON load + aggregation
│   ├── portfolio_digest/             # standalone string/dict/list drills + asserts
│   ├── trade_fx_normalization/       # messy CSV + Decimal + FX
│   └── event_ingestion/              # generators + checkpointing
├── sqlite_s3/
│   ├── csv_sqlite_upsert/            # idempotent SQLite load
│   ├── sql_analytics/                # window-function SQL
│   └── s3_partitioned_upload/        # S3 retries + verification
└── spark/
    ├── dedup_monthly_aggregation/    # latest-wins dedup + partitioned write
    └── velocity_fraud/               # rolling window + broadcast join
```

## Run

Pure Python and SQLite exercises need only Python 3.10+:

```bash
python3 python/stdlib_pipeline_drill/stdlib_pipeline_drill.py
python3 python/json_transaction_report/json_transaction_report.py
python3 python/portfolio_digest/portfolio_digest.py
python3 python/trade_fx_normalization/trade_fx_normalization.py
python3 python/event_ingestion/event_ingestion.py
python3 sqlite_s3/csv_sqlite_upsert/csv_sqlite_upsert.py
python3 sqlite_s3/sql_analytics/sql_analytics.py
```

S3 and Spark exercises need the packages in `requirements.txt`:

```bash
pip install -r requirements.txt
python3 sqlite_s3/s3_partitioned_upload/s3_partitioned_upload.py
python3 spark/dedup_monthly_aggregation/dedup_monthly_aggregation.py
python3 spark/velocity_fraud/velocity_fraud.py
```

## Regenerate data

```bash
python3 generate_data.py
```

The generator is seeded and writes into each exercise's `data/` directory.
Regenerating the Spark parquet input needs `pyarrow`.

## Suggested order

1. `stdlib_pipeline_drill` — strings, collections, CSV and JSON warm-up
2. `json_transaction_report` — JSON loading and aggregation
3. `portfolio_digest` — strings, dict/list combos, comprehensions, `key=`
4. `trade_fx_normalization` — parsing, Decimal and reference-data joins
5. `event_ingestion` — generators, deduplication and checkpointing
6. `csv_sqlite_upsert` — idempotent writes
7. `sql_analytics` — window functions and reconciliation
8. `s3_partitioned_upload` — retries and verification
9. `dedup_monthly_aggregation` — Spark dedup and partitioned output
10. `velocity_fraud` — Spark rolling windows and broadcast joins

No solutions are included.
