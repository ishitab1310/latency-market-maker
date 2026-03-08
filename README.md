# Latency-Aware Market Making Simulator

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Quant Finance](https://img.shields.io/badge/Quant-Finance-green)
![Algorithmic Trading](https://img.shields.io/badge/Algorithmic-Trading-orange)


**Tech Stack:** Python, NumPy, Pandas, Matplotlib, Market Microstructure, Algorithmic Trading

## Overview

This project implements a **limit order book exchange simulator** and a **latency-aware market making agent**. The simulator replays historical trade data and evaluates how **network latency affects the profitability of a market maker**.

The system includes:
- a matching engine
- a limit order book
- a market environment
- a market making agent based on the **Avellaneda–Stoikov optimal market making model**
- experiments analyzing latency vs profitability

The goal is to demonstrate a key result from market microstructure research:

Higher latency leads to worse execution quality and reduced profitability for market makers.

---

## Features

### Exchange Simulation
- Limit order book implementation
- Matching engine for market and limit orders
- Order and trade processing

### Market Environment
- Historical trade replay
- Latency modeling
- Market simulation loop

### Market Maker Agent
- Avellaneda–Stoikov market making strategy
- Inventory risk management
- Dynamic bid/ask quoting
- Profit and inventory tracking

### Experiments and Analysis
- Latency vs profitability experiment
- Price and PnL visualization
- Inventory tracking
- Performance metrics including Sharpe ratio and max drawdown

---

## Project Structure

```
latency-market-maker/
│
├── agents/
│       rl_market_maker.py
│       momentum_trader.py
│       noise_trader.py
│
├── analysis/
│       performance_metrics.py
│       plots.py
│       run_analysis.py
│       results/
│
├── config/
│       simulation_config.yaml
│
├── data/
│       BTCUSDT-trades-2019-03.csv
│       data_loader.py
│
├── environment/
│       market_env.py
│
├── exchange/
│       matching_engine.py
│       order.py
│       order_book.py
│
├── experiments/
│       latency_experiment.py
│       latency_sweep.py
│
├── notebooks/
│       test_data.py
│
├── rl/
│       model.py
│       replay_buffer.py
│       train.py
│
├── paper/
│
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository and install dependencies.

```
git clone <repository-url>
cd latency-market-maker
pip install -r requirements.txt
```

---

## Data


The simulator uses historical cryptocurrency trade data.

Due to GitHub file size limits, the dataset is not included in the repository.

Download the Binance trade dataset and place it in:

```
data/BTCUSDT-trades-2019-03.csv
```



The dataset contains:
- trade price
- trade quantity
- trade side
- timestamp

These trades are replayed sequentially to simulate real market activity.

---

## Running the Simulation

Run the main latency experiment:

```
python -m experiments.latency_experiment
```

This simulation:
- replays historical trades
- allows the market maker to quote bid/ask orders
- tracks inventory and profit over time
- generates price and PnL plots

Output plots are saved to:

```
analysis/results/
```

---
## Example Results

### Latency vs Market Maker Profitability

![Latency vs Profit](analysis/results/latency_vs_pnl.png)

### Market Maker PnL

![PnL](analysis/results/pnl.png)

### Inventory Over Time

![Inventory](analysis/results/inventory.png)

## Latency Experiment

To evaluate the impact of latency on market making performance, run:

```
python -m experiments.latency_sweep
```

The experiment runs the simulation with multiple latency levels:

```
1 ms
5 ms
10 ms
20 ms
50 ms
```

For each latency level, the simulator records the final profit of the market maker and generates the plot:

```
analysis/results/latency_vs_pnl.png
```

---

## Market Making Model

The market maker uses the **Avellaneda–Stoikov optimal market making model**.

Reservation price:

```
r = mid_price - inventory * gamma * sigma^2
```

Optimal spread:

```
spread = gamma * sigma^2 + (2 / gamma) * log(1 + gamma / k)
```

Where:

- `gamma` = risk aversion parameter  
- `sigma` = volatility estimate  
- `k` = market liquidity parameter  

This model dynamically adjusts bid and ask quotes based on:
- inventory exposure
- market volatility
- liquidity conditions

---

## Performance Metrics

The simulator computes standard trading performance metrics:

- Profit and loss (PnL)
- Sharpe ratio
- Maximum drawdown

Metrics are implemented in:

```
analysis/performance_metrics.py
```

---

## Example Results

Typical experiment output:

```
Running latency: 1
Profit: 60.26

Running latency: 5
Profit: 57.37

Running latency: 10
Profit: 52.11

Running latency: 20
Profit: 59.33

Running latency: 50
Profit: 53.15
```

Resulting plot:

```
analysis/results/latency_vs_pnl.png
```

This demonstrates the microstructure effect:

```
higher latency -> reduced market making performance
```

---

## Future Improvements

Possible extensions to the simulator include:

- multi-level order book depth
- informed trader simulation
- reinforcement learning market maker
- order cancellation and queue priority modeling
- multi-asset simulations

---

