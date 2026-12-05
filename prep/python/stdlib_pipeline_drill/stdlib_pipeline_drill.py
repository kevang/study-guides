"""
Standard-library pipeline drill.

Input:     data/transactions.csv — messy transaction rows
Reference: data/accounts.json — account metadata
Output:    data/summary.json

Implement the pipeline in order; each function feeds the next:

    load_rows -> normalize_fields -> parse_money -> parse_timestamps
    -> split_tags -> drop_incomplete -> deduplicate -> enrich_accounts
    -> build_report -> write_report

Run the script to execute the whole pipeline.
"""
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "transactions.csv"
ACCOUNTS_PATH = Path(__file__).parent / "data" / "accounts.json"
OUTPUT_PATH = Path(__file__).parent / "data" / "summary.json"


def load_rows(path):
    """Read the CSV into a list of raw dictionaries."""
    raise NotImplementedError


def normalize_fields(rows):
    """Trim text fields; title-case merchant, upper-case currency and
    lower-case status."""
    raise NotImplementedError


def parse_money(rows):
    """Convert amount strings to Decimal. Strip currency symbols and commas;
    parentheses mean negative. Leave invalid amounts as None."""
    raise NotImplementedError


def parse_timestamps(rows):
    """Convert occurred_at to datetime. Accept ISO-8601 and
    YYYY/MM/DD HH:MM:SS. Leave invalid values as None."""
    raise NotImplementedError


def split_tags(rows):
    """Replace the tags string with a sorted list of unique lowercase tags.
    Tags are separated by "|" or ";".
    """
    raise NotImplementedError


def drop_incomplete(rows):
    """Keep rows with txn_id, account, merchant, amount, occurred_at and a
    status in settled/pending/failed, with currency USD, EUR or GBP."""
    raise NotImplementedError


def deduplicate(rows):
    """Keep one row per txn_id, using the latest occurred_at."""
    raise NotImplementedError


def enrich_accounts(rows, accounts_path):
    """Attach account_name, region and tier from the JSON reference. Use
    "Unknown" and "unknown" for missing values."""
    raise NotImplementedError


def build_report(rows):
    """Return a report with:
      accounts          one entry per account, sorted by total descending,
                        containing total, transaction_count, top_merchant
                        and monthly_totals
      top_transactions  the five largest transactions
      tag_counts        tag frequency
    Store Decimal values as strings.
    """
    raise NotImplementedError


def write_report(report, path):
    """Write the report as indented JSON and return the output path."""
    raise NotImplementedError


if __name__ == "__main__":
    rows = load_rows(DATA_PATH)
    rows = normalize_fields(rows)
    rows = parse_money(rows)
    rows = parse_timestamps(rows)
    rows = split_tags(rows)
    rows = drop_incomplete(rows)
    rows = deduplicate(rows)
    rows = enrich_accounts(rows, ACCOUNTS_PATH)
    report = build_report(rows)
    print(write_report(report, OUTPUT_PATH))
