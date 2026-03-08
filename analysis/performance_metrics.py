import numpy as np


def sharpe_ratio(pnl_history):

    returns = np.diff(pnl_history)

    if len(returns) == 0:
        return 0

    mean = np.mean(returns)
    std = np.std(returns)

    if std == 0:
        return 0

    return mean / std * np.sqrt(252)


def max_drawdown(pnl_history):

    pnl = np.array(pnl_history)

    peak = np.maximum.accumulate(pnl)

    drawdown = (pnl - peak)

    return drawdown.min()