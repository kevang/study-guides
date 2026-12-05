"""
Incremental order-event ingestion.

Inputs:
  data/events/*.jsonl     order lifecycle events, split across files and re-delivered
  data/market_prices.csv  symbol, price_ts, price
  data/checkpoint.json    processed-file state

Read new event files as a generator, validate and deduplicate events by
event_id, and rebuild the latest state per order. For open or partially
filled orders, attach the latest market price at or before the order's last
event and compute remaining notional.

Write canonical order states to data/orders.jsonl and update the checkpoint
atomically. A second run with no new files must be a no-op. Report counts and
the five largest open orders by notional.

Event fields: event_id, order_id, symbol, side, event_type, event_ts, and
optional quantity and price. Event types: submitted, acknowledged,
partial_fill, filled, cancelled, rejected, amended.
"""
from pathlib import Path

EVENTS_DIR = Path(__file__).parent / "data" / "events"
PRICES_PATH = Path(__file__).parent / "data" / "market_prices.csv"
CHECKPOINT_PATH = Path(__file__).parent / "data" / "checkpoint.json"
OUTPUT_PATH = Path(__file__).parent / "data" / "orders.jsonl"


if __name__ == "__main__":
    # Your implementation here.
    pass
