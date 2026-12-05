"""Generate sample data for the practice exercises."""
import csv
import json
import random
import sqlite3
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path

random.seed(42)
BASE = Path(__file__).parent

CURRENCIES = ["USD", "EUR", "GBP", "JPY"]
STATUSES = ["settled", "pending", "failed"]
MERCHANTS = ["Whole Foods", "Amazon", "Shell", "Delta Airlines", "Netflix", "Uber", "Target", "Starbucks"]
ACCOUNTS = [f"acct_{100 + i}" for i in range(12)]


def out(*parts):
    path = BASE.joinpath(*parts)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def gen_json_transaction_report():
    records = []
    tid = 1

    def base_record(**overrides):
        nonlocal tid
        record = {
            "transaction_id": f"txn_{tid:05d}",
            "account_id": random.choice(ACCOUNTS),
            "amount": str(round(random.uniform(5, 800), 2)),
            "currency": random.choice(CURRENCIES),
            "timestamp": (
                datetime(2024, 3, 1, tzinfo=timezone.utc)
                + timedelta(minutes=random.randint(0, 40000))
            ).isoformat(),
            "merchant": random.choice(MERCHANTS),
            "status": random.choice(["settled", "settled", "settled", "pending", "failed"]),
        }
        record.update(overrides)
        tid += 1
        return record

    for _ in range(50):
        records.append(base_record())

    malformed = [
        {"account_id": ""},
        {"amount": "not_a_number"},
        {"amount": "-50.00"},
        {"amount": "0.00"},
        {"currency": "XXX"},
        {"timestamp": "03/05/2024 not-a-time"},
        {"merchant": ""},
    ]
    for override in malformed:
        records.append(base_record(**override))

    missing_ts = base_record()
    del missing_ts["timestamp"]
    records.append(missing_ts)

    missing_id = base_record()
    del missing_id["transaction_id"]
    records.append(missing_id)

    random.shuffle(records)
    with open(out("python", "json_transaction_report", "data", "transactions.json"), "w") as f:
        json.dump(records, f, indent=2)

    print(f"transactions.json: {len(records)} records")


def gen_csv_sqlite_upsert():
    rows = []
    tid = 1
    dates = [datetime(2024, 3, 1) + timedelta(days=i) for i in range(10)]

    for d in dates:
        for _ in range(4):
            rows.append({
                "transaction_id": f"ctxn_{tid:05d}",
                "account_id": random.choice(ACCOUNTS),
                "amount": f"{round(random.uniform(-200, 900), 2)}",
                "currency": random.choice(CURRENCIES),
                "txn_date": d.strftime("%Y-%m-%d"),
            })
            tid += 1

    rows.append({
        "transaction_id": "ctxn_00003",
        "account_id": "acct_100",
        "amount": "999.99",
        "currency": "USD",
        "txn_date": "2024-03-01",
    })

    rows.extend([
        {"transaction_id": "ctxn_bad1", "account_id": "", "amount": "50.00", "currency": "USD", "txn_date": "2024-03-02"},
        {"transaction_id": "ctxn_bad2", "account_id": "acct_101", "amount": "abc", "currency": "USD", "txn_date": "2024-03-03"},
        {"transaction_id": "", "account_id": "acct_102", "amount": "75.00", "currency": "USD", "txn_date": "2024-03-04"},
        {"transaction_id": "ctxn_bad4", "account_id": "acct_103", "amount": "60.00", "currency": "ZZZ", "txn_date": "2024-03-05"},
    ])
    random.shuffle(rows)

    path = out("sqlite_s3", "csv_sqlite_upsert", "data", "daily_transactions.csv")
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["transaction_id", "account_id", "amount", "currency", "txn_date"],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"daily_transactions.csv: {len(rows)} rows")


def gen_sql_analytics():
    db_path = out("sqlite_s3", "sql_analytics", "data", "analytics.db")
    db_path.unlink(missing_ok=True)

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE transactions (
            transaction_id TEXT PRIMARY KEY,
            account_id TEXT NOT NULL,
            amount NUMERIC NOT NULL,
            currency TEXT NOT NULL,
            txn_date TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE account_snapshots (
            account_id TEXT PRIMARY KEY,
            reported_balance NUMERIC NOT NULL,
            snapshot_date TEXT NOT NULL
        )
    """)

    accounts = ACCOUNTS[:8]
    start = datetime(2024, 1, 1)
    tid = 1
    balances = {account: Decimal("0") for account in accounts}

    for day in range(90):
        d = start + timedelta(days=day)
        for account in accounts:
            if random.random() < 0.6:
                for _ in range(random.randint(1, 3)):
                    amount = Decimal(str(round(random.uniform(-300, 600), 2)))
                    if random.random() < 0.03:
                        amount *= 6
                    balances[account] += amount
                    cur.execute(
                        "INSERT INTO transactions VALUES (?, ?, ?, ?, ?)",
                        (f"txn_{tid:06d}", account, float(amount), "USD", d.strftime("%Y-%m-%d")),
                    )
                    tid += 1

    for i, account in enumerate(accounts):
        reported = balances[account]
        if i in (1, 4):
            reported += Decimal("150.00")
        cur.execute(
            "INSERT INTO account_snapshots VALUES (?, ?, ?)",
            (account, float(reported), "2024-03-30"),
        )

    conn.commit()
    count = cur.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
    conn.close()
    print(f"analytics.db: {count} transactions, {len(accounts)} accounts")


def gen_s3_partitioned_upload():
    records = []
    dates = [datetime(2024, 3, 1) + timedelta(days=i) for i in range(5)]
    tid = 1
    for d in dates:
        for _ in range(8):
            ts = d + timedelta(minutes=random.randint(0, 1439))
            records.append({
                "transaction_id": f"ptxn_{tid:05d}",
                "account_id": random.choice(ACCOUNTS),
                "amount": str(round(random.uniform(5, 500), 2)),
                "currency": "USD",
                "timestamp": ts.isoformat() + "Z",
                "status": "settled",
            })
            tid += 1

    path = out("sqlite_s3", "s3_partitioned_upload", "data", "transactions_clean.json")
    with open(path, "w") as f:
        json.dump(records, f, indent=2)

    print(f"transactions_clean.json: {len(records)} records across {len(dates)} dates")


def gen_portfolio_digest():
    # In-memory exercise; no external data file needed.
    out("python", "portfolio_digest", "data", ".gitkeep").write_text("")
    print("portfolio_digest: in-memory data (no data file)")


def gen_dedup_monthly_aggregation():
    months = [(2024, 1), (2024, 2), (2024, 3)]
    all_ids = [f"stxn_{i:05d}" for i in range(1, 151)]

    def make_record(tid, ingestion_offset_min):
        year, month = random.choice(months)
        day = random.randint(1, 27)
        ts = datetime(year, month, day, random.randint(0, 23), random.randint(0, 59))
        ingestion_ts = ts + timedelta(minutes=ingestion_offset_min)
        return {
            "transaction_id": tid,
            "account_id": random.choice(ACCOUNTS),
            "amount": round(random.uniform(10, 700), 2),
            "timestamp": ts.isoformat(),
            "ingestion_timestamp": ingestion_ts.isoformat(),
        }

    file1 = [make_record(tid, 5) for tid in all_ids]
    reingested_ids = random.sample(all_ids, 30)
    file2 = [make_record(tid, 120) for tid in reingested_ids]
    new_ids_1 = [f"stxn_{i:05d}" for i in range(151, 181)]
    file2 += [make_record(tid, 5) for tid in new_ids_1]
    new_ids_2 = [f"stxn_{i:05d}" for i in range(181, 221)]
    file3 = [make_record(tid, 5) for tid in new_ids_2]

    for name, data in [("part-1.json", file1), ("part-2.json", file2), ("part-3.json", file3)]:
        path = out("spark", "dedup_monthly_aggregation", "data", "input", name)
        with open(path, "w") as f:
            for record in data:
                f.write(json.dumps(record) + "\n")

    total = len(file1) + len(file2) + len(file3)
    unique = len(set(all_ids) | set(new_ids_1) | set(new_ids_2))
    print(f"dedup input: 3 files, {total} raw records, {unique} unique transaction_ids")


def gen_velocity_fraud():
    try:
        import pyarrow as pa
        import pyarrow.parquet as pq
    except ImportError:
        print("velocity fraud transactions.parquet skipped (install pyarrow to regenerate)")
        return

    fraud_accounts = {"acct_100", "acct_105"}
    records = []
    tid = 1
    base = datetime(2024, 4, 1, 9, 0, 0)

    for account in ACCOUNTS:
        cursor = base + timedelta(hours=random.randint(0, 48))
        for _ in range(random.randint(15, 25)):
            if account in fraud_accounts and random.random() < 0.35:
                burst_start = cursor
                for _ in range(random.randint(3, 4)):
                    ts = burst_start + timedelta(minutes=random.uniform(0, 8))
                    records.append({
                        "transaction_id": f"ftxn_{tid:05d}",
                        "account_id": account,
                        "amount": round(random.uniform(510, 1200), 2),
                        "timestamp": ts.isoformat(),
                    })
                    tid += 1
                cursor += timedelta(hours=random.randint(2, 10))
            else:
                ts = cursor + timedelta(minutes=random.randint(1, 600))
                records.append({
                    "transaction_id": f"ftxn_{tid:05d}",
                    "account_id": account,
                    "amount": round(random.uniform(5, 480), 2),
                    "timestamp": ts.isoformat(),
                })
                tid += 1
                cursor = ts

    table = pa.table({
        "transaction_id": [r["transaction_id"] for r in records],
        "account_id": [r["account_id"] for r in records],
        "amount": [r["amount"] for r in records],
        "timestamp": [r["timestamp"] for r in records],
    })
    pq.write_table(table, out("spark", "velocity_fraud", "data", "input", "transactions.parquet"))

    path = out("spark", "velocity_fraud", "data", "input", "accounts_reference.csv")
    with open(path, "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["account_id", "account_holder_name", "account_type"])
        first_names = ["Alex", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Sam", "Jamie", "Drew", "Cameron", "Avery", "Quinn"]
        last_names = ["Chen", "Patel", "Garcia", "Kim", "Nguyen", "Smith", "Brown", "Davis", "Lee", "Martin", "Clark", "Lewis"]
        for i, account in enumerate(ACCOUNTS):
            writer.writerow([account, f"{first_names[i]} {last_names[i]}", random.choice(["checking", "savings"])])

    print(f"velocity fraud input: {len(records)} transactions, {len(ACCOUNTS)} accounts")


def gen_trade_fx_normalization():
    trades = """trade_id,account_id,trade_date,symbol,side,quantity,amount,currency
TRD-001,ACCT-100,2024-03-01,AAPL,BUY,10,"$1,500.00",USD
TRD-002,ACCT-101,2024-03-01,MSFT,SELL,5,"2,000.00",EUR
TRD-003,ACCT-100,03/02/2024,SAP,BUY,3,"1,250.50",EUR
TRD-004,ACCT-102,2024-03-02,RY,buy,2,"$500.00",USD
TRD-005,ACCT-103,02-Mar-2024,BP,SELL,4,"(400.00)",GBP
TRD-006,ACCT-104,2024-03-03,7203.T,BUY,100,"150000",JPY
TRD-007,ACCT-105,2024-03-03,VOD,BUY,10,"£275.00",GBP
TRD-008,ACCT-106,2024-03-04,TSLA,BUY,1,"N/A",USD
TRD-009,ACCT-107,2024-03-04,NVDA,BUY,0,"$100.00",USD
TRD-010,ACCT-108,2024-03-01,AAPL,BUY,1,"$100.00",USD
TRD-010,ACCT-108,2024-03-05,AAPL,BUY,1,"$120.00",USD
TRD-011, ,2024-03-05,MSFT,BUY,1,"$100.00",USD
TRD-012,ACCT-109,2024-13-01,MSFT,BUY,1,"$100.00",USD
TRD-013,ACCT-110,2024-03-05,SHOP,HOLD,2,"$200.00",USD
TRD-014,ACCT-111,2024-03-05,ORCL,BUY,2,"$200.00",CAD
TRD-015,ACCT-112,2024-03-05,IBM,BUY,2.5,"$200.00",USD
TRD-016,ACCT-113,2024-03-06,SONY,BUY,10,"3000",JPY
TRD-017,ACCT-114,2024-03-06,HSBA,BUY,5,"1,000.00",GBP
TRD-018,ACCT-115,2024-03-06,NESN,BUY,2,"500.00",CHF
TRD-019,ACCT-116,2024-03-06,UBER,SELL,3,"$330.00",USD
TRD-020,ACCT-117,2024-03-07,AAPL,BUY,1,"$0.00",USD
TRD-021,ACCT-118,2024-03-07,TM,BUY,10,"25000",JPY
TRD-022,ACCT-119,2024-03-07,BARC,SELL,4,"800.00",GBP
TRD-023,ACCT-120,2024-03-08,MSFT,BUY,1,"$1,000.00",usd
"""
    rates = """currency,rate_date,rate_to_usd
EUR,2024-03-01,1.0800
EUR,2024-03-04,1.0900
EUR,2024-03-04,1.0950
EUR,2024-03-06,1.1000
GBP,2024-03-01,1.2600
GBP,2024-03-05,1.2700
JPY,2024-03-01,0.00670
JPY,2024-03-05,0.00680
USD,2024-03-01,1.0000
CHF,2024-03-06,not_a_rate
GBP,2024-03-07,
"""
    with open(out("python", "trade_fx_normalization", "data", "trades.csv"), "w", newline="") as f:
        f.write(trades)
    with open(out("python", "trade_fx_normalization", "data", "fx_rates.csv"), "w", newline="") as f:
        f.write(rates)

    print("trade fx data: trades.csv + fx_rates.csv")


def gen_event_ingestion():
    events = """{"event_id":"evt-001","order_id":"ORD-100","symbol":"AAPL","side":"BUY","event_type":"submitted","event_ts":"2024-04-01T09:30:00Z","quantity":100,"price":170.00}
{"event_id":"evt-002","order_id":"ORD-100","symbol":"AAPL","side":"BUY","event_type":"acknowledged","event_ts":"2024-04-01T09:30:01Z"}
{"event_id":"evt-003","order_id":"ORD-100","symbol":"AAPL","side":"BUY","event_type":"partial_fill","event_ts":"2024-04-01T09:30:05Z","quantity":40,"price":170.10}
{"event_id":"evt-004","order_id":"ORD-100","symbol":"AAPL","side":"BUY","event_type":"filled","event_ts":"2024-04-01T09:30:10Z","quantity":60,"price":170.20}
{"event_id":"evt-005","order_id":"ORD-101","symbol":"MSFT","side":"SELL","event_type":"submitted","event_ts":"2024-04-01T09:31:00Z","quantity":50,"price":410.00}
{"event_id":"evt-006","order_id":"ORD-101","symbol":"MSFT","side":"SELL","event_type":"acknowledged","event_ts":"2024-04-01T09:31:01Z"}
{"event_id":"evt-007","order_id":"ORD-101","symbol":"MSFT","side":"SELL","event_type":"cancelled","event_ts":"2024-04-01T09:31:30Z"}
{"event_id":"evt-008","order_id":"ORD-102","symbol":"NVDA","side":"BUY","event_type":"submitted","event_ts":"2024-04-01T09:32:00Z","quantity":10,"price":900.00}
{"event_id":"evt-009","order_id":"ORD-102","symbol":"NVDA","side":"BUY","event_type":"acknowledged","event_ts":"2024-04-01T09:32:02Z"}
{"event_id":"evt-010","order_id":"ORD-102","symbol":"NVDA","side":"BUY","event_type":"amended","event_ts":"2024-04-01T09:32:10Z","quantity":20,"price":895.00}
{"event_id":"evt-011","order_id":"ORD-102","symbol":"NVDA","side":"BUY","event_type":"partial_fill","event_ts":"2024-04-01T09:33:00Z","quantity":5,"price":894.50}
{"event_id":"evt-012","order_id":"ORD-103","symbol":"TSLA","side":"BUY","event_type":"submitted","event_ts":"2024-04-01T09:35:00Z","quantity":30,"price":180.00}
{"event_id":"evt-013","order_id":"ORD-103","symbol":"TSLA","side":"BUY","event_type":"rejected","event_ts":"2024-04-01T09:35:01Z","reason":"risk_limit"}
{"event_id":"evt-014","order_id":"ORD-104","symbol":"AMZN","side":"BUY","event_type":"submitted","event_ts":"2024-04-01T09:36:00Z","quantity":15,"price":175.00}
{"event_id":"evt-015","order_id":"ORD-104","symbol":"AMZN","side":"BUY","event_type":"acknowledged","event_ts":"2024-04-01T09:36:02Z"}
{"event_id":"evt-016","order_id":"ORD-104","symbol":"AMZN","side":"BUY","event_type":"filled","event_ts":"2024-04-01T09:36:10Z","quantity":15,"price":175.25}
{"event_id":"evt-017","order_id":"ORD-104","symbol":"AMZN","side":"BUY","event_type":"cancelled","event_ts":"2024-04-01T09:36:20Z"}
{"event_id":"evt-018","order_id":"ORD-105","symbol":"META","side":"buy","event_type":"submitted","event_ts":"2024-04-01T09:37:00Z","quantity":12,"price":500.00}
{"event_id":"evt-019","order_id":"ORD-105","symbol":"META","side":"BUY","event_type":"acknowledged","event_ts":"2024-04-01T09:37:01Z"}
{"event_id":"evt-020","order_id":"ORD-105","symbol":"META","side":"BUY","event_type":"partial_fill","event_ts":"2024-04-01T09:37:05Z","quantity":4,"price":499.50}
{"event_id":"evt-021","order_id":"ORD-106","symbol":"GOOG","side":"SELL","event_type":"submitted","event_ts":"2024-04-01T09:38:00Z","quantity":8,"price":140.00}
{"event_id":"evt-021","order_id":"ORD-106","symbol":"GOOG","side":"SELL","event_type":"submitted","event_ts":"2024-04-01T09:38:00Z","quantity":8,"price":140.00}
{"event_id":"evt-022","order_id":"ORD-106","symbol":"GOOG","side":"SELL","event_type":"acknowledged","event_ts":"2024-04-01T09:38:01Z"}
{"event_id":"evt-023","order_id":"ORD-106","symbol":"GOOG","side":"SELL","event_type":"filled","event_ts":"2024-04-01T09:38:10Z","quantity":8,"price":140.10}
{"event_id":"evt-024","order_id":"ORD-107","symbol":"AAPL","side":"BUY","event_type":"submitted","event_ts":"2024-04-01T09:39:00Z","quantity":25,"price":171.00}
{"event_id":"evt-025","order_id":"ORD-107","symbol":"AAPL","side":"BUY","event_type":"acknowledged","event_ts":"2024-04-01T09:39:01Z"}
{"event_id":"evt-026","order_id":"ORD-107","symbol":"AAPL","side":"BUY","event_type":"filled","event_ts":"2024-04-01T09:38:59Z","quantity":25,"price":170.90}
not json at all
{"event_id":"evt-027","order_id":"ORD-108","symbol":"MSFT","side":"BUY","event_type":"submitted","event_ts":"not-a-timestamp","quantity":10,"price":410.00}
{"event_id":"evt-028","order_id":"ORD-109","symbol":"NFLX","side":"HOLD","event_type":"submitted","event_ts":"2024-04-01T09:40:00Z","quantity":5,"price":600.00}
{"event_id":"evt-029","order_id":"ORD-110","symbol":"IBM","side":"BUY","event_type":"unknown_event","event_ts":"2024-04-01T09:41:00Z","quantity":5,"price":190.00}
{"event_id":"evt-030","order_id":"","symbol":"ORCL","side":"BUY","event_type":"submitted","event_ts":"2024-04-01T09:42:00Z","quantity":5,"price":120.00}
{"event_id":"evt-031","order_id":"ORD-111","symbol":"UBER","side":"SELL","event_type":"submitted","event_ts":"2024-04-01T09:43:00Z","quantity":-3,"price":75.00}
{"event_id":"evt-032","order_id":"ORD-112","symbol":"SHOP","side":"BUY","event_type":"submitted","event_ts":"2024-04-01T09:44:00Z","quantity":10,"price":70.00}
{"event_id":"evt-033","order_id":"ORD-112","symbol":"SHOP","side":"BUY","event_type":"acknowledged","event_ts":"2024-04-01T09:44:01Z"}
{"event_id":"evt-034","order_id":"ORD-112","symbol":"SHOP","side":"BUY","event_type":"partial_fill","event_ts":"2024-04-01T09:44:10Z","quantity":3,"price":70.10}
{"event_id":"evt-035","order_id":"ORD-113","symbol":"AMD","side":"BUY","event_type":"submitted","event_ts":"2024-04-01T09:45:00Z","quantity":20,"price":160.00}
{"event_id":"evt-036","order_id":"ORD-113","symbol":"AMD","side":"BUY","event_type":"acknowledged","event_ts":"2024-04-01T09:45:01Z"}
{"event_id":"evt-037","order_id":"ORD-113","symbol":"AMD","side":"BUY","event_type":"cancelled","event_ts":"2024-04-01T09:45:05Z"}
{"event_id":"evt-038","order_id":"ORD-113","symbol":"AMD","side":"BUY","event_type":"filled","event_ts":"2024-04-01T09:45:10Z","quantity":20,"price":160.00}
"""
    prices = """symbol,price_ts,price
AAPL,2024-04-01T09:29:00Z,169.50
AAPL,2024-04-01T09:35:00Z,170.30
AAPL,2024-04-01T09:40:00Z,170.80
MSFT,2024-04-01T09:30:00Z,409.00
MSFT,2024-04-01T09:40:00Z,411.00
NVDA,2024-04-01T09:30:00Z,901.00
NVDA,2024-04-01T09:33:30Z,896.00
TSLA,2024-04-01T09:35:00Z,179.00
AMZN,2024-04-01T09:36:00Z,175.10
META,2024-04-01T09:37:00Z,498.00
META,2024-04-01T09:45:00Z,501.00
GOOG,2024-04-01T09:38:00Z,140.00
SHOP,2024-04-01T09:44:00Z,69.50
SHOP,2024-04-01T09:50:00Z,71.00
AMD,2024-04-01T09:45:00Z,159.00
"""
    lines = events.strip().splitlines()
    parts = [lines[:16], lines[16:32], lines[32:] + lines[:4]]
    for i, part in enumerate(parts, 1):
        path = out("python", "event_ingestion", "data", "events", f"part-{i}.jsonl")
        with open(path, "w") as f:
            f.write("\n".join(part) + "\n")

    with open(out("python", "event_ingestion", "data", "market_prices.csv"), "w", newline="") as f:
        f.write(prices)
    with open(out("python", "event_ingestion", "data", "checkpoint.json"), "w") as f:
        json.dump({"processed_files": [], "last_event_ts": None}, f, indent=2)

    print(f"event ingestion data: {len(parts)} event files, market prices, checkpoint")


def gen_stdlib_pipeline_drill():
    transactions = """txn_id,account,merchant,amount,currency,occurred_at,status,tags
 T001 , ACC-100 ,  acme coffee , $12.50 , usd ,2024-04-01T08:15:00, SETTLED ,coffee|food
T002,ACC-101,Book Nook,"$1,250.00",USD,2024-04-01T09:00:00,pending,books; gifts
T003,ACC-100,Acme Coffee,"(4.25)",GBP,2024-04-02T10:30:00,Settled,coffee
T004,ACC-102,Travel Co,"2,400.50",EUR,2024/04/02 11:00:00,settled,travel|work
T005,,Unknown Vendor,$50.00,USD,2024-04-03T12:00:00,settled,misc
T006,ACC-103,  Gadget Hub  , £99.99 ,gbp,2024-04-03T13:45:00,SETTLED,tech ; home
T007,ACC-101,Book Nook,N/A,USD,2024-04-04T08:00:00,settled,books
T008,ACC-104,Green Grocer,$75.20,USD,not-a-date,settled,food
T009,ACC-102,Travel Co,"$300.00",XXX,2024-04-04T09:00:00,settled,travel
T010,ACC-105,Cafe 42,$8.00,USD,2024-04-05T07:30:00,unknown,food
T011,ACC-103,Gadget Hub,"$1,000.00",USD,2024-04-05T15:15:00,settled,tech|home
T012,ACC-100,Acme Coffee,$9.75,USD,2024-04-06T08:45:00,settled,coffee | food
T013,ACC-106,Office Mart,"$220.10",USD,2024-04-06T10:00:00,settled,work
T014,ACC-104,Green Grocer,$12.00,USD,2024-04-07T11:30:00,settled,food
T015,ACC-107,Gym Pro,$45.00,USD,2024-04-07T18:00:00,pending,health
T002,ACC-101,Book Nook,"$1,275.00",USD,2024-04-08T09:30:00,settled,books|gifts
T016,ACC-101,Book Nook,$18.00,USD,2024-04-08T12:00:00,settled,books
T017,ACC-108,Paint Place,"$64.40",USD,2024-04-09T14:00:00,settled,home
T018,ACC-103,Gadget Hub,$39.99,USD,2024-04-09T16:30:00,settled,tech
T019,ACC-100,Acme Coffee,$6.50,USD,2024-04-10T08:00:00,settled,coffee
T020,ACC-109,Music Box,$15.00,USD,2024-04-10T20:00:00,settled,fun
T021,ACC-102,Travel Co,"$450.00",USD,2024-04-11T13:00:00,settled,travel
T022,ACC-105,Cafe 42,"$7.25",USD,2024-04-11T07:45:00,settled,food|coffee
T023,ACC-110,Pet Shop,$32.00,USD,2024-04-12T10:00:00,settled,home
T024,ACC-107,Gym Pro,$45.00,USD,2024-04-12T18:00:00,settled,health
T025,ACC-104,Green Grocer,$22.75,USD,2024-04-13T11:00:00,settled,food
T026,ACC-103,Gadget Hub,$129.99,USD,2024-04-13T17:00:00,settled,tech
T027,ACC-100,Acme Coffee,$5.25,USD,2024-04-14T08:30:00,settled,coffee
T028,ACC-111,Book Nook,$21.00,USD,2024-04-14T15:00:00,settled,books
T029,ACC-102,Travel Co,$600.00,USD,2024-04-15T09:00:00,pending,travel
,ACC-112,No Id Shop,$11.00,USD,2024-04-15T10:00:00,settled,misc
T030,ACC-113,Corner Store,$13.00,USD,2024-04-15T11:00:00,settled,misc
T031,ACC-114,   ,$14.00,USD,2024-04-15T12:00:00,settled,misc
"""
    accounts = {
        "ACC-100": {"name": "Acme Holdings", "region": "west", "tier": "gold"},
        "ACC-101": {"name": "Book Nook Ltd", "region": "east", "tier": "silver"},
        "ACC-102": {"name": "Travel Co", "region": "north", "tier": "gold"},
        "ACC-103": {"name": "Gadget Hub", "region": "west", "tier": "platinum"},
        "ACC-104": {"name": "Green Grocer", "region": "south", "tier": "silver"},
        "ACC-105": {"name": "Cafe 42", "region": "east", "tier": "bronze"},
        "ACC-106": {"name": "Office Mart", "region": "north", "tier": "silver"},
        "ACC-107": {"name": "Gym Pro", "region": "south", "tier": "bronze"},
        "ACC-108": {"name": "Paint Place", "region": "west", "tier": "bronze"},
        "ACC-109": {"name": "Music Box", "region": "east", "tier": "bronze"},
        "ACC-110": {"name": "Pet Shop", "region": "south", "tier": "silver"},
        "ACC-111": {"name": "Book Nook Online", "region": "east", "tier": "gold"},
        "ACC-112": {"name": "No Id Shop", "region": "west", "tier": "bronze"},
    }

    with open(out("python", "stdlib_pipeline_drill", "data", "transactions.csv"), "w", newline="") as f:
        f.write(transactions)
    with open(out("python", "stdlib_pipeline_drill", "data", "accounts.json"), "w") as f:
        json.dump(accounts, f, indent=2)

    print(f"stdlib pipeline data: {len(transactions.strip().splitlines()) - 1} transactions + account reference")


if __name__ == "__main__":
    gen_json_transaction_report()
    gen_portfolio_digest()
    gen_trade_fx_normalization()
    gen_event_ingestion()
    gen_csv_sqlite_upsert()
    gen_sql_analytics()
    gen_s3_partitioned_upload()
    gen_dedup_monthly_aggregation()
    gen_velocity_fraud()
    print("\nAll sample datasets generated.")
