import random
from exchange.order import Order


class NoiseTrader:

    def __init__(self, trader_id):

        self.trader_id = trader_id
        self.order_id = 0

    def act(self, price):

        side = random.choice(["buy", "sell"])

        self.order_id += 1

        # random price around market

        price = price + random.uniform(-1,1)

        return Order(
            self.order_id,
            self.trader_id,
            side,
            price,
            random.uniform(0.01,0.1)
        )