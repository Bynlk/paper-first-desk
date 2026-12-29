#!/usr/bin/env python3
"""Fetch daily crypto spot candles from two public sources, no API key.

Primary: Binance Vision public data (BTCUSDT, ETHUSDT).
Second source: Kraken public OHLC (XBTUSD, ETHUSD).
Writes desk.py CSV format. The still-forming current UTC day is dropped.
Quote currencies differ (USDT vs USD), so small close differences are
expected and are exactly what check-data's tolerance is for.
"""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

PAIRS = {
    "BTC": ("BTCUSDT", "XBTUSD", "XXBTZUSD"),
    "ETH": ("ETHUSDT", "ETHUSD", "XETHZUSD"),
}


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ai-trading-desk/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise RuntimeError(f"Could not fetch {url}: {exc}") from exc


def binance_rows(symbol, pair, limit):
    url = (f"https://data-api.binance.vision/api/v3/klines"
           f"?symbol={pair}&interval=1d&limit={limit}")
    rows = []
    for k in get_json(url):
        ts = datetime.fromtimestamp(k[0] / 1000, tz=timezone.utc)
        rows.append([ts.date().isoformat(), symbol, k[1], k[2], k[3], k[4], k[5],
                     "binance-vision-public"])
    return rows


def kraken_rows(symbol, pair, result_key):
    url = f"https://api.kraken.com/0/public/OHLC?pair={pair}&interval=1440"
    data = get_json(url)
    if data.get("error"):
        raise RuntimeError(f"Kraken error: {data['error']}")
    candles = data["result"].get(result_key) or next(
        v for k, v in data["result"].items() if k != "last")
    rows = []
    for k in candles:
        ts = datetime.fromtimestamp(k[0], tz=timezone.utc)
        rows.append([ts.date().isoformat(), symbol, k[1], k[2], k[3], k[4], k[6],
                     "kraken-public"])
    return rows


def write_csv(path, rows):
    today = datetime.now(timezone.utc).date().isoformat()
    rows = [r for r in rows if r[0] < today]
    rows.sort(key=lambda r: (r[1], r[0]))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["timestamp", "symbol", "open", "high", "low",
                         "close", "volume", "source"])
        writer.writerows(rows)
    return len(rows), (rows[0][0], rows[-1][0]) if rows else (None, None)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--symbols", default="BTC,ETH")
    parser.add_argument("--limit", type=int, default=1000)
    args = parser.parse_args(argv)

    primary, second = [], []
    for symbol in [s.strip().upper() for s in args.symbols.split(",") if s.strip()]:
        if symbol not in PAIRS:
            print(json.dumps({"error": f"unsupported symbol {symbol}, "
                                        f"known: {sorted(PAIRS)}"}))
            return 2
        b_pair, k_pair, k_key = PAIRS[symbol]
        try:
            primary += binance_rows(symbol, b_pair, args.limit)
            second += kraken_rows(symbol, k_pair, k_key)
        except RuntimeError as exc:
            print(str(exc), file=sys.stderr)
            return 1

    p_path = os.path.join(args.out_dir, "crypto_daily_binance.csv")
    s_path = os.path.join(args.out_dir, "crypto_daily_kraken.csv")
    p_count, p_range = write_csv(p_path, primary)
    s_count, s_range = write_csv(s_path, second)
    print(json.dumps({
        "primary": {"path": p_path, "rows": p_count, "range": p_range},
        "second": {"path": s_path, "rows": s_count, "range": s_range},
        "note": "current UTC day dropped as incomplete; USDT vs USD quotes differ slightly",
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
