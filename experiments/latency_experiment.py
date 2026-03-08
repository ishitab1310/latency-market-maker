from environment.market_env import MarketEnv
from data.data_loader import TradeDataLoader
from exchange.order import Order
from agents.rl_market_maker import RLMarketMaker
from analysis.plots import plot_pnl

env = MarketEnv()

loader = TradeDataLoader("data/BTCUSDT-trades-2019-03.csv")

mm = RLMarketMaker()

prices = []

order_id = 0
pnl_history = []
latencies = []

for i in range(5000):
    lat = env.latency_model.sample()
    latencies.append(lat)
    trade = loader.next_trade()

    if trade is None:
        break

    price = trade["price"]
    qty = trade["qty"]
    side = "sell" if trade["is_sell"] else "buy"

    # MARKET ORDER ARRIVES
    order = Order(order_id, "market", side, price, qty)
    order_id += 1

    env.step(order)

    # MARKET MAKER POSTS QUOTES
    quotes = mm.quote(price)

    bid = quotes[0]
    ask = quotes[1]

    env.step(bid)
    env.step(ask)

    # SIMULATE MARKET HITTING QUOTES
    if side == "buy":
        mm.update_inventory("sell", ask.price, ask.quantity)

    else:
        mm.update_inventory("buy", bid.price, bid.quantity)

    pnl = mm.pnl(price)

    pnl_history.append(pnl)

    prices.append(price)

    print(i, price, "Inventory:", mm.inventory, "PnL:", pnl)

print("Total trades:", len(env.engine.trades))



from analysis.plots import plot_pnl, plot_prices

plot_prices(prices)
plot_pnl(pnl_history)
from analysis.plots import plot_latency

plot_latency(latencies)
from analysis.run_analysis import run_metrics

run_metrics(pnl_history)