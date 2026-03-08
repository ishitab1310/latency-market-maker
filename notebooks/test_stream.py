from data.data_loader import TradeDataLoader

loader = TradeDataLoader("data/BTCUSDT-trades-2019-03.csv")

for _ in range(5):

    trade = loader.next_trade()

    print(trade.price, trade.qty)