# Risk rules and gates

These defaults are starting conventions, not financial advice. Replace them
with your own in your project's `config.json`.

## Default limits

- Mode: paper only. The script refuses live mode.
- Risk per trade: at most 0.5% of the paper account, measured by loss at the stop.
- Daily loss limit: 2% of account. Hitting it blocks new orders that day.
- Drawdown from peak: size halves at 5%, quarters at 10%, all trading stops
  at 15% until the owner restarts it.
- Total open risk: at most 2% of account across all open positions.
- Allocation cap: no strategy above 35% of the account; the rest can sit in cash.
- Price freshness: an order needs a price no older than the configured limit.
- Kill switch: a file named `KILL` in the project root blocks every order.
  Only the owner removes it.

## Gates

1. **Data gate.** `check-data` passes, or blocked rows are explained and
   excluded with the reason logged.
2. **Idea gate.** Name the source, entry, exit, stop, who pays, and profit
   left after costs. No payer named, no test.
3. **Test gate.** Walk-forward backtest with fees and slippage, traded on
   the next bar, every run logged in `trials.csv`.
4. **Judge gate.** T-stat beats the pass mark for the true trial count,
   Sharpe beats buy-and-hold after costs, at least 100 trades.
5. **Allocation gate.** Shares explained in one line each.
6. **Paper gate.** At least 30 days of paper trading with Guard checks on
   every order and fills logged.
7. **Audit gate.** Gap score stays above -2, or size steps down
   automatically. One proposed change a week at most, counted as a new rule.

There is no go-live gate in this project. Moving real money is out of scope.
