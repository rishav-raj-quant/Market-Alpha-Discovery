# Market Alpha Discovery

A collection of Python experiments around market data analysis, technical features and simple trading-signal research.

The repository is a research prototype. It is not a live trading system, and the current code should not be treated as evidence of a profitable strategy.

## What is in the repository

- `notebooks/01_Market_Analysis.py` — calculations using OHLCV input, including returns, rolling volatility, moving averages, RSI and basic market statistics.
- `notebooks/02_Feature_Engineering.py` — feature-generation examples. Its current demo creates synthetic price and volume series; use real, timestamped data for market research.
- `notebooks/03_Alpha_Signal_Discovery.py` — feature/return correlations, a weighted alpha score and a simple signal backtest.
- `notebooks/04_Portfolio_Optimization.py` — portfolio-optimisation experiment.
- `applications/01_Autonomous_Trading_Bot.py` — a bot-shaped code example with placeholder signal calculations and simulated trade bookkeeping.

## Current limitations

Some parts are intentionally incomplete. The trading-bot signal methods and performance calculation now raise NotImplementedError until real calculations and a dated trade ledger are added. Its order method only updates an in-memory position and returns a simulated status. The current example does not connect to a broker or execute live orders.

The signal research also needs stronger safeguards before any result can be interpreted: align features with future returns correctly, avoid look-ahead leakage, use chronological or walk-forward splits, include fees and slippage, and compare against simple baselines.

## Running the experiments

Install the dependencies in `requirements.txt`. For the analysis notebooks, provide a DataFrame with timestamped OHLCV data in the format expected by the relevant class. The synthetic example in the feature-engineering module can run without a market-data feed, but it is only a software demonstration.

## Results

There are no verified strategy-performance results in this repository at present. See `EXPERIMENTS_RESULTS.md` for the status of the earlier illustrative tables and the evidence required before publishing measured results.

This project is for research and learning only. It is not investment advice or a recommendation to trade.
