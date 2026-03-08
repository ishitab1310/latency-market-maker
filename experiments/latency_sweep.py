from data.data_loader import TradeDataLoader
from environment.market_env import MarketEnv
from agents.rl_market_maker import RLMarketMaker
from exchange.order import Order

import matplotlib.pyplot as plt


def run_simulation(latency):

    loader = TradeDataLoader("data/BTCUSDT-trades-2019-03.csv")

    env = MarketEnv()
    env.latency_model.mean = latency

    mm = RLMarketMaker()

    order_id = 0

    for i in range(5000):

        trade = loader.next_trade()

        if trade is None:
            break

        price = trade["price"]
        qty = trade["qty"]
        side = "sell" if trade["is_sell"] else "buy"

        order = Order(order_id, "market", side, price, qty)
        order_id += 1

        env.step(order)

        quotes = mm.quote(price)

        bid = quotes[0]
        ask = quotes[1]

        delay_steps = int(latency / 5)

        for _ in range(delay_steps):
            loader.next_trade()

        env.step(bid)
        env.step(ask)

        if side == "buy":
            mm.update_inventory("sell", ask.price, ask.quantity)
        else:
            mm.update_inventory("buy", bid.price, bid.quantity)

    return mm.pnl(price)


def main():

    latencies = [1, 5, 10, 20, 50]
    profits = []

    for lat in latencies:

        print("Running latency:", lat)

        pnl = run_simulation(lat)

        profits.append(pnl)

        print("Profit:", pnl)

    plt.plot(latencies, profits, marker="o")
    plt.xlabel("Latency (ms)")
    plt.ylabel("Profit")
    plt.title("Latency vs Market Maker Profitability")

    plt.savefig("analysis/results/latency_vs_pnl.png")

    plt.show()


if __name__ == "__main__":
    main()