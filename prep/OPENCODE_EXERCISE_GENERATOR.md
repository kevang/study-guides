# Exercise Generator Brief

Use this file with opencode to add a new exercise to this repo.

## Context

Finance data-engineering interview prep. Every exercise is a folder inside
one of three groups:

- `python/` — standard-library data work
- `sqlite_s3/` — SQLite, SQL and boto3/moto
- `spark/` — PySpark

See `README.md` for the current list and `generate_data.py` for the fixtures.

## Script conventions

- One script per exercise, named after its folder.
- Put the whole task in a short module docstring: inputs, required behavior,
  and what to print or write.
- State only the tools and patterns the exercise should use. Keep the
  docstring to roughly 15-25 lines.
- Provide constants and at most one function stub. The candidate designs the
  rest.
- Ship stubs only.
- Use Decimal for money, `boto3` for S3 and `pyspark` for Spark exercises.
- Keep generated data in the exercise's `data/` folder.

## Data conventions

Build fixtures that make the intended solution natural:

- messy rows, duplicates and invalid values
- latest-wins deduplication
- reference-data joins and rate selection
- rolling time windows
- retries with backoff
- streaming with generators
- checkpointed, idempotent writes
- aggregation tasks that rely on sorting and maxima

## Adding an exercise

1. Create `<group>/<exercise_name>/<exercise_name>.py` and its `data/` folder.
2. Add a `gen_<exercise_name>()` function to `generate_data.py` and call it
   from `__main__`.
3. Update the layout, run commands and suggested order in `README.md`.
