import matplotlib.pyplot as plt
import os


def plot_prices(prices):

    os.makedirs("analysis/results", exist_ok=True)

    plt.figure()

    plt.plot(prices)

    plt.title("Market Price")

    plt.xlabel("Step")
    plt.ylabel("Price")

    plt.savefig("analysis/results/price.png")

    plt.close()


def plot_pnl(pnl):

    os.makedirs("analysis/results", exist_ok=True)

    plt.figure()

    plt.plot(pnl)

    plt.title("Market Maker PnL")

    plt.xlabel("Step")
    plt.ylabel("PnL")

    plt.savefig("analysis/results/pnl.png")

    plt.close()

def plot_latency(latencies):

    import matplotlib.pyplot as plt
    import os

    os.makedirs("analysis/results", exist_ok=True)

    plt.figure()

    plt.hist(latencies, bins=50)

    plt.title("Latency Distribution")

    plt.xlabel("Latency (ms)")
    plt.ylabel("Frequency")

    plt.savefig("analysis/results/latency.png")

    plt.close()