"""
Portfolio digest exercises as small standalone functions.

Implement every function stub below so that the assertions at the bottom pass. Each function is standalone: the assertions pass raw constants or literal inputs directly, and no assertion relies on another function's return value. Use only the Python standard library and plain floats for money. The constants (POSITIONS, SECTOR_NAMES, PRICE_UPDATES, TAGS) are already loaded and valid; do not read or write files. Do not change the constants or the assertions.
"""

POSITIONS = [
    {"symbol": "AAPL",  "name": "  apple   inc. ",         "sector": "tech",      "quantity": 120, "price": 189.30},
    {"symbol": "MSFT",  "name": "MICROSOFT corporation",   "sector": "tech",      "quantity": 45,  "price": 410.20},
    {"symbol": "GOOGL", "name": "alphabet inc. class a",   "sector": "tech",      "quantity": 30,  "price": 173.50},
    {"symbol": "JPM",   "name": "jpmorgan   CHASE & co.",  "sector": "financial", "quantity": 80,  "price": 198.10},
    {"symbol": "GS",    "name": "goldman sachs group",     "sector": "financial", "quantity": 25,  "price": 455.75},
    {"symbol": "XOM",   "name": "  exxon mobil corp  ",    "sector": "energy",    "quantity": 140, "price": 113.40},
    {"symbol": "CVX",   "name": "chevron corporation",     "sector": "energy",    "quantity": 60,  "price": 156.80},
    {"symbol": "JNJ",   "name": "johnson & johnson",       "sector": "health",    "quantity": 55,  "price": 147.25},
    {"symbol": "PFE",   "name": "pfizer inc.",             "sector": "health",    "quantity": 200, "price": 27.90},
    {"symbol": "BRK.B", "name": "berkshire hathaway cl b", "sector": "financial", "quantity": 35,  "price": 408.55},
    {"symbol": "TSLA",  "name": "tesla, inc.",             "sector": "tech",      "quantity": 50,  "price": 175.00},
    {"symbol": "NEE",   "name": "nextera   energy inc.",   "sector": "utility",   "quantity": 90,  "price": 71.20},
]

SECTOR_NAMES = {
    "tech": "Technology",
    "financial": "Financials",
    "energy": "Energy",
    "health": "Health Care",
    "utility": "Utilities",
}

# (symbol, new_price) updates to apply
PRICE_UPDATES = [
    ("AAPL", 191.05),
    ("TSLA", 182.40),
    ("PFE", 28.35),
    ("XOM", 115.10),
]

TAGS = {
    "AAPL": "mega-cap;growth;quality",
    "MSFT": "mega-cap;growth;quality",
    "GOOGL": "mega-cap;growth",
    "JPM": "mega-cap;value;bank",
    "GS": "large-cap;value;bank",
    "XOM": "mega-cap;value;dividend",
    "CVX": "large-cap;value;dividend",
    "JNJ": "mega-cap;defensive;dividend",
    "PFE": "large-cap;defensive;dividend",
    "BRK.B": "mega-cap;value;conglomerate",
    "TSLA": "large-cap;growth;volatile",
    "NEE": "large-cap;defensive;dividend",
}


def normalize_name(name):
    """Return `name` stripped at both ends, with every run of internal whitespace collapsed to a single space, then converted with str.title(). Example: "  apple   inc. " -> "Apple Inc."."""
    raise NotImplementedError


def build_label(position, sector_names):
    """Return f"{symbol}  {normalized_name} [{sector_display}]" for `position`: normalized_name is position["name"] stripped at both ends with internal whitespace runs collapsed to one space and then title-cased, sector_display is sector_names[position["sector"]], and there are exactly two spaces between symbol and name. Example: build_label(POSITIONS[0], SECTOR_NAMES) == "AAPL  Apple Inc. [Technology]". Do not mutate `position`."""
    raise NotImplementedError


def updates_dict(updates):
    """Return a dict mapping each symbol to its new price from `updates`, a list of (symbol, new_price) pairs. Build it with a dict comprehension, dict(), or unpacking; do not mutate `updates`. Example: updates_dict([("A", 1.5), ("B", 2.0)]) == {"A": 1.5, "B": 2.0}."""
    raise NotImplementedError


def apply_price_updates(positions, updates):
    """Return a new list of new position dicts where each position's "price" is replaced by the new price for its "symbol" found in `updates` (list of (symbol, new_price) pairs); positions without a matching symbol keep their original price. Preserve input order and all other fields. Do not mutate `positions` or any dict inside it."""
    raise NotImplementedError


def compute_market_value(position):
    """Return the float market value of `position` as position["quantity"] * position["price"]. Do not mutate `position`."""
    raise NotImplementedError


def parse_tags(tag_string):
    """Split `tag_string` on ";", strip leading and trailing whitespace from each piece, drop empty pieces, and return the resulting list of tag strings in order. Example: parse_tags(" value ; dividend ; ") == ["value", "dividend"]."""
    raise NotImplementedError


def format_tag_display(tag_string):
    """Return a display string for `tag_string`: split on ";", strip each piece, drop empty pieces, join the tags with ", ", then replace every "-" with a space. Example: format_tag_display("mega-cap;growth;quality") == "mega cap, growth, quality"."""
    raise NotImplementedError


def merge_position_fields(position, extra_fields):
    """Return a new dict containing all key/value pairs from `position` updated and overwritten by all key/value pairs from `extra_fields` (extra_fields wins on conflicts). Do not mutate `position` or `extra_fields`. Use dict merge/update (|, {**...}, or copy/update)."""
    raise NotImplementedError


def enrich_position(position, updates, tags, sector_names):
    """Return one new dict with exactly these keys for `position`: "symbol", "name" (position["name"] normalized per build_label rules), "sector" (position["sector"]), "sector_name" (sector_names[sector_key]), "label" (same format as build_label), "quantity", "price" (updated via `updates` if position["symbol"] has an update, otherwise the original price), "market_value" (quantity * updated price as float), "tags" (tags[position["symbol"]] split on ";", stripped, empty pieces dropped), "tags_display" (tags joined with ", " with "-" replaced by a space). Use a dict merge/update while building it. Do not mutate any input."""
    raise NotImplementedError


def group_by_sector(positions):
    """Return a dict mapping each position's "sector" value to a list of the position dicts in that sector, preserving each position's relative order from `positions`. Use dict.setdefault() or collections.defaultdict(list). Do not mutate `positions`."""
    raise NotImplementedError


def sector_totals(positions):
    """Return a dict mapping each sector value present in `positions` to the sum of market values (quantity * price) of the positions in that sector. Build the result with a dict comprehension (you may group positions by sector first). Do not mutate `positions`."""
    raise NotImplementedError


def rank_positions(positions):
    """Return a new list of the position dicts sorted by market value (quantity * price) from highest to lowest; when two positions have equal market value, order them by symbol ascending (A-Z). Use sorted(..., key=...) with a tuple key. Do not mutate `positions`."""
    raise NotImplementedError


def best_position(positions):
    """Return the position dict with the highest market value (quantity * price), using max(..., key=...). Assume `positions` is non-empty. Do not mutate `positions`."""
    raise NotImplementedError


def worst_position(positions):
    """Return the position dict with the lowest market value (quantity * price), using min(..., key=...). Assume `positions` is non-empty. Do not mutate `positions`."""
    raise NotImplementedError


def top_positions(positions, n):
    """Return a list of the `n` position dicts with the largest market values (quantity * price), highest first, using heapq.nlargest(n, positions, key=...). If n exceeds len(positions), return all positions in descending market-value order. Do not mutate `positions`."""
    raise NotImplementedError


def bottom_positions(positions, n):
    """Return a list of the `n` position dicts with the smallest market values (quantity * price), lowest first, using heapq.nsmallest(n, positions, key=...). If n exceeds len(positions), return all positions in ascending market-value order. Do not mutate `positions`."""
    raise NotImplementedError


def first_n_ranked(positions, n):
    """Return the first `n` position dicts in the ranking order defined in rank_positions (market value descending, ties by symbol ascending), using slicing. Example: first_n_ranked(POSITIONS, 3) has symbols ["AAPL", "MSFT", "XOM"]. Do not mutate `positions`."""
    raise NotImplementedError


def all_prices_positive(positions):
    """Return True if every position has price > 0 and False otherwise, using all(). Return True for an empty list. Do not mutate `positions`."""
    raise NotImplementedError


def has_large_position(positions, threshold):
    """Return True if at least one position has market value (quantity * price) strictly greater than `threshold` and False otherwise, using any(). A market value equal to threshold does not count. Do not mutate `positions`."""
    raise NotImplementedError


def count_tags(tags_by_symbol):
    """Return a collections.Counter mapping each tag to how many times it appears across all semicolon-separated tag strings in `tags_by_symbol` (a dict mapping symbol -> tag string). Split each string on ";", strip each piece, and skip empty pieces. Example: count_tags({"A": "x;y", "B": "y"}) == Counter({"y": 2, "x": 1}). Do not mutate `tags_by_symbol`."""
    raise NotImplementedError


def format_rank_line(rank, position, sector_names):
    """Return f"{rank}. {label} - {market_value:.2f}" where label follows the build_label rules for `position` and `sector_names`, and market_value is quantity * price as float. Do not mutate any input. Example: format_rank_line(1, POSITIONS[0], SECTOR_NAMES) == "1. AAPL  Apple Inc. [Technology] - 22716.00"."""
    raise NotImplementedError


def numbered_ranking(positions, sector_names):
    """Sort `positions` by the rank_positions rules (market value descending, ties by symbol ascending), then return a list of formatted lines using enumerate(..., start=1); each line is exactly f"{index}. {label} - {market_value:.2f}" using the same label and value format as format_rank_line. Do not mutate any input."""
    raise NotImplementedError


if __name__ == "__main__":
    from collections import Counter
    from math import isclose

    # normalize_name
    assert normalize_name("  apple   inc. ") == "Apple Inc."
    assert normalize_name("MICROSOFT corporation") == "Microsoft Corporation"
    assert normalize_name("tesla, inc.") == "Tesla, Inc."
    assert normalize_name("\t jpmorgan \n CHASE & co. ") == "Jpmorgan Chase & Co."

    # build_label
    assert build_label(POSITIONS[0], SECTOR_NAMES) == "AAPL  Apple Inc. [Technology]"
    assert build_label(POSITIONS[9], SECTOR_NAMES) == "BRK.B  Berkshire Hathaway Cl B [Financials]"
    assert POSITIONS[0]["name"] == "  apple   inc. "

    # updates_dict
    assert updates_dict(PRICE_UPDATES) == {"AAPL": 191.05, "TSLA": 182.40, "PFE": 28.35, "XOM": 115.10}
    assert updates_dict([]) == {}
    assert updates_dict([("A", 1.5), ("B", 2.25)]) == {"A": 1.5, "B": 2.25}

    # apply_price_updates
    updated = apply_price_updates(POSITIONS, PRICE_UPDATES)
    assert updated is not POSITIONS
    assert len(updated) == len(POSITIONS)
    assert updated[0] is not POSITIONS[0]
    by_symbol = {p["symbol"]: p for p in updated}
    assert by_symbol["AAPL"]["price"] == 191.05
    assert by_symbol["TSLA"]["price"] == 182.40
    assert by_symbol["PFE"]["price"] == 28.35
    assert by_symbol["XOM"]["price"] == 115.10
    assert by_symbol["MSFT"]["price"] == 410.20
    assert POSITIONS[0]["price"] == 189.30
    assert apply_price_updates([{"symbol": "ZZZ", "price": 1.0}], PRICE_UPDATES) == [{"symbol": "ZZZ", "price": 1.0}]

    # compute_market_value
    assert compute_market_value({"quantity": 4, "price": 10.5}) == 42.0
    assert isclose(compute_market_value(POSITIONS[0]), 22716.0)
    p = {"quantity": 2, "price": 3.0}
    assert compute_market_value(p) == 6.0 and p == {"quantity": 2, "price": 3.0}

    # parse_tags
    assert parse_tags("mega-cap;growth;quality") == ["mega-cap", "growth", "quality"]
    assert parse_tags(" value ; dividend ; ") == ["value", "dividend"]
    assert parse_tags("") == []
    assert parse_tags(";;a;;") == ["a"]

    # format_tag_display
    assert format_tag_display("mega-cap;growth;quality") == "mega cap, growth, quality"
    assert format_tag_display(" value ; dividend ; ") == "value, dividend"
    assert format_tag_display("") == ""

    # merge_position_fields
    base = {"symbol": "AAPL", "price": 189.30}
    extra = {"price": 191.05, "sector": "tech"}
    merged = merge_position_fields(base, extra)
    assert merged == {"symbol": "AAPL", "price": 191.05, "sector": "tech"}
    assert merged is not base and merged is not extra
    assert base == {"symbol": "AAPL", "price": 189.30}
    assert extra == {"price": 191.05, "sector": "tech"}

    # enrich_position
    enriched = enrich_position(POSITIONS[0], PRICE_UPDATES, TAGS, SECTOR_NAMES)
    assert set(enriched) == {"symbol", "name", "sector", "sector_name", "label", "quantity", "price", "market_value", "tags", "tags_display"}
    assert enriched["symbol"] == "AAPL"
    assert enriched["name"] == "Apple Inc."
    assert enriched["sector"] == "tech"
    assert enriched["sector_name"] == "Technology"
    assert enriched["label"] == "AAPL  Apple Inc. [Technology]"
    assert enriched["quantity"] == 120
    assert enriched["price"] == 191.05
    assert isclose(enriched["market_value"], 22926.0)
    assert enriched["tags"] == ["mega-cap", "growth", "quality"]
    assert enriched["tags_display"] == "mega cap, growth, quality"
    assert POSITIONS[0]["price"] == 189.30
    enriched_msft = enrich_position(POSITIONS[1], PRICE_UPDATES, TAGS, SECTOR_NAMES)
    assert enriched_msft["price"] == 410.20
    assert isclose(enriched_msft["market_value"], 18459.0)

    # group_by_sector
    grouped = group_by_sector(POSITIONS)
    assert set(grouped) == {"tech", "financial", "energy", "health", "utility"}
    assert [p["symbol"] for p in grouped["tech"]] == ["AAPL", "MSFT", "GOOGL", "TSLA"]
    assert [p["symbol"] for p in grouped["financial"]] == ["JPM", "GS", "BRK.B"]
    assert [p["symbol"] for p in grouped["energy"]] == ["XOM", "CVX"]
    assert [p["symbol"] for p in grouped["health"]] == ["JNJ", "PFE"]
    assert [p["symbol"] for p in grouped["utility"]] == ["NEE"]
    assert group_by_sector([]) == {}

    # sector_totals
    small_positions = [
        {"sector": "tech", "quantity": 2, "price": 5.0},
        {"sector": "tech", "quantity": 3, "price": 10.0},
        {"sector": "energy", "quantity": 1, "price": 20.0},
    ]
    assert sector_totals(small_positions) == {"tech": 40.0, "energy": 20.0}
    totals = sector_totals(POSITIONS)
    assert set(totals) == {"tech", "financial", "energy", "health", "utility"}
    assert isclose(totals["tech"], 55130.0)
    assert isclose(totals["financial"], 41541.0)
    assert isclose(totals["energy"], 25284.0)
    assert isclose(totals["health"], 13678.75)
    assert isclose(totals["utility"], 6408.0)

    # rank_positions
    assert [p["symbol"] for p in rank_positions(POSITIONS)] == ["AAPL", "MSFT", "XOM", "JPM", "BRK.B", "GS", "CVX", "TSLA", "JNJ", "NEE", "PFE", "GOOGL"]
    tie_positions = [
        {"symbol": "BBB", "quantity": 1, "price": 10.0},
        {"symbol": "AAA", "quantity": 1, "price": 10.0},
        {"symbol": "CCC", "quantity": 2, "price": 10.0},
    ]
    assert [p["symbol"] for p in rank_positions(tie_positions)] == ["CCC", "AAA", "BBB"]

    # best_position / worst_position
    assert best_position(POSITIONS)["symbol"] == "AAPL"
    assert worst_position(POSITIONS)["symbol"] == "GOOGL"
    assert best_position([{"symbol": "X", "quantity": 1, "price": 5.0}, {"symbol": "Y", "quantity": 2, "price": 3.0}])["symbol"] == "Y"
    assert worst_position([{"symbol": "X", "quantity": 1, "price": 5.0}, {"symbol": "Y", "quantity": 2, "price": 3.0}])["symbol"] == "X"

    # top_positions / bottom_positions
    assert [p["symbol"] for p in top_positions(POSITIONS, 3)] == ["AAPL", "MSFT", "XOM"]
    assert [p["symbol"] for p in bottom_positions(POSITIONS, 2)] == ["GOOGL", "PFE"]
    assert [p["symbol"] for p in top_positions(POSITIONS, 99)] == ["AAPL", "MSFT", "XOM", "JPM", "BRK.B", "GS", "CVX", "TSLA", "JNJ", "NEE", "PFE", "GOOGL"]
    assert [p["symbol"] for p in bottom_positions(POSITIONS, 99)] == ["GOOGL", "PFE", "NEE", "JNJ", "TSLA", "CVX", "GS", "BRK.B", "JPM", "XOM", "MSFT", "AAPL"]

    # first_n_ranked
    assert [p["symbol"] for p in first_n_ranked(POSITIONS, 3)] == ["AAPL", "MSFT", "XOM"]
    assert [p["symbol"] for p in first_n_ranked(tie_positions, 2)] == ["CCC", "AAA"]
    assert first_n_ranked(POSITIONS, 0) == []

    # all_prices_positive
    assert all_prices_positive(POSITIONS) is True
    assert all_prices_positive([{"price": 1.0}, {"price": 0.0}]) is False
    assert all_prices_positive([{"price": -2.0}]) is False
    assert all_prices_positive([]) is True

    # has_large_position
    assert has_large_position(POSITIONS, 20000) is True
    assert has_large_position(POSITIONS, 25000) is False
    assert has_large_position([{"quantity": 1, "price": 20000.0}], 20000) is False
    assert has_large_position([{"quantity": 2, "price": 10000.0}], 20000) is False
    assert has_large_position([{"quantity": 1, "price": 20000.01}], 20000) is True

    # count_tags
    assert count_tags(TAGS) == Counter({"mega-cap": 7, "growth": 4, "quality": 2, "value": 5, "bank": 2, "large-cap": 5, "dividend": 5, "defensive": 3, "conglomerate": 1, "volatile": 1})
    assert count_tags({"A": "x;y", "B": "y"}) == Counter({"y": 2, "x": 1})
    assert count_tags({}) == Counter()

    # format_rank_line
    assert format_rank_line(1, POSITIONS[0], SECTOR_NAMES) == "1. AAPL  Apple Inc. [Technology] - 22716.00"
    assert format_rank_line(3, POSITIONS[1], SECTOR_NAMES) == "3. MSFT  Microsoft Corporation [Technology] - 18459.00"
    assert format_rank_line(2, {"symbol": "NEE", "name": "nextera   energy inc.", "sector": "utility", "quantity": 90, "price": 71.20}, SECTOR_NAMES) == "2. NEE  Nextera Energy Inc. [Utilities] - 6408.00"

    # numbered_ranking
    small = [
        {"symbol": "AAA", "name": "alpha  co", "sector": "tech", "quantity": 2, "price": 10.0},
        {"symbol": "BBB", "name": "beta inc", "sector": "energy", "quantity": 1, "price": 10.0},
    ]
    assert numbered_ranking(small, SECTOR_NAMES) == ["1. AAA  Alpha Co [Technology] - 20.00", "2. BBB  Beta Inc [Energy] - 10.00"]
    lines = numbered_ranking(POSITIONS, SECTOR_NAMES)
    assert len(lines) == len(POSITIONS)
    assert lines[0] == "1. AAPL  Apple Inc. [Technology] - 22716.00"
    assert lines[-1] == "12. GOOGL  Alphabet Inc. Class A [Technology] - 5205.00"

    print("All assertions passed.")
