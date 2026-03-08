from exchange.order import Order


class MomentumTrader:

    def __init__(self, trader_id):

        self.trader_id = trader_id
        self.order_id = 0

    def act(self, price, prev_price):

        side = "buy" if price > prev_price else "sell"

        self.order_id += 1

        return Order(
            self.order_id,
            self.trader_id,
            side,
            price,
            0.05
        )