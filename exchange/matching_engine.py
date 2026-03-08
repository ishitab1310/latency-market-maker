from exchange.order_book import OrderBook


class MatchingEngine:

    def __init__(self):

        self.order_book = OrderBook()
        self.trades = []

    def process_order(self, order):

        if order.price is None:
            return None

        self.order_book.add_order(order)

        bid = self.order_book.best_bid()
        ask = self.order_book.best_ask()

        if bid is not None and ask is not None and bid >= ask:

            trade_price = (bid + ask) / 2

            self.trades.append(trade_price)

            return trade_price

        return None