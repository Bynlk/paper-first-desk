# Examples

`synthetic_prices.csv` is generated demo data (800 daily bars, symbol DEMO),
not market data. It exists so the pipeline can be smoke-tested end to end:

```bash
python3 ../scripts/desk.py check-data synthetic_prices.csv
python3 ../scripts/desk.py regime synthetic_prices.csv
python3 ../scripts/desk.py backtest synthetic_prices.csv --strategy trend
```

Any number produced from this file proves the code runs. It proves nothing
about any real market or strategy, and must be labeled demo data in content.
