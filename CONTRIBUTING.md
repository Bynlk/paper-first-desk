# Contributing

Thanks for considering a contribution. This project has one job: make
strategy testing harder to fool. Contributions that strengthen the gates
are the most valuable.

## Ground rules

- **Paper only.** No live-trading, broker, or exchange order code, and no
  API-key handling. Pull requests that add them will be declined.
- **No profit claims.** Don't add strategies marketed as profitable, and
  don't present demo/synthetic results as market evidence.
- **Standard library only.** `scripts/` must run on a bare Python 3.10+
  install. That constraint is a feature.
- **Every change needs a test.** Synthetic data only in tests and examples;
  never commit real account data, credentials, or personal information.

## Getting started

```bash
python3 -m unittest discover -s tests -v
python3 scripts/desk.py check-data examples/synthetic_prices.csv
```

## Good first contributions

- New data-quality checks for `check-data` (with a failing-case test).
- Additional example strategies for `backtest`, clearly labeled as examples.
- Documentation fixes and clearer error messages.
- Edge cases: empty CSVs, single-symbol files, timezone-naive timestamps.

## Pull requests

1. Fork, branch, make the change, add/adjust tests.
2. Run the full test suite; paste the result in the PR description.
3. Describe what self-deception your change prevents, or what it fixes.

## Reporting issues

Include the command you ran, the (synthetic or anonymized) input shape, and
the JSON output. Never paste API keys or real account data into an issue.
