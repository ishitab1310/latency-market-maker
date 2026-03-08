from analysis.performance_metrics import sharpe_ratio, max_drawdown
import numpy as np


def run_metrics(pnl_history):

    sharpe = sharpe_ratio(pnl_history)
    drawdown = max_drawdown(pnl_history)

    print("Sharpe Ratio:", sharpe)
    print("Max Drawdown:", drawdown)