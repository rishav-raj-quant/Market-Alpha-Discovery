# Market Alpha Discovery — Results Status

## Current status

The repository contains exploratory market-analysis and signal-generation code, but it does not currently contain a reproducible backtest that supports the performance figures previously listed in this file.

The earlier tables included annual returns, Sharpe and Sortino ratios, drawdowns, trade counts, regime accuracy and portfolio weights. The repository does not provide the underlying dated trades, input data, complete strategy implementation, transaction-cost assumptions or run logs needed to reproduce those figures. They should therefore not be read as measured results and have been removed from the results summary.

## What is needed before reporting performance

A future experiment should record:

1. Data source, instruments, date range, sampling frequency and data-cleaning steps.
2. Exact feature definitions and the timestamp at which each feature becomes available.
3. Chronological train, validation and test periods, or a documented walk-forward procedure.
4. Signal thresholds, position sizing, execution assumptions, fees, spread and slippage.
5. A benchmark such as buy-and-hold or a simple moving-average strategy.
6. Trade-level records and portfolio equity curve.
7. Return, volatility, Sharpe, maximum drawdown, turnover and trade statistics calculated from those records.
8. Code version, random seed and environment information.

The autonomous trading-bot example now raises NotImplementedError for signal and performance calculations. Its trade method only updates an in-memory position and returns a simulated status; it does not submit broker orders.

## Next experiment

Start with one instrument and one clearly specified signal. Generate the signals from historical OHLCV data, shift them so that a trade cannot use information from the same period's close, and evaluate them on a held-out chronological period after costs.

Until that work is complete, this repository has no verified alpha-performance claim.
