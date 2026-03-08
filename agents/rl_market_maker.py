import math
from exchange.order import Order


class RLMarketMaker:

    def __init__(self):

        self.order_id = 100000

        self.inventory = 0
        self.cash = 0

        # Avellaneda–Stoikov parameters
        self.gamma = 0.1
        self.sigma = 2
        self.k = 1.5

        # NEW: risk limits
        self.max_inventory = 1.0

    def quote(self, mid_price):

        # reservation price (inventory risk adjustment)
        reservation_price = (
            mid_price
            - self.inventory * self.gamma * self.sigma**2
        )

        # optimal spread
        spread = (
            self.gamma * self.sigma**2
            + (2 / self.gamma) * math.log(1 + self.gamma / self.k)
        )

        bid_price = reservation_price - spread / 2
        ask_price = reservation_price + spread / 2

        # inventory risk control
        if self.inventory > self.max_inventory:
            bid_price -= 0.5

        if self.inventory < -self.max_inventory:
            ask_price += 0.5

        bid = Order(
            self.order_id,
            "mm",
            "buy",
            bid_price,
            0.01
        )

        ask = Order(
            self.order_id + 1,
            "mm",
            "sell",
            ask_price,
            0.01
        )

        self.order_id += 2

        return [bid, ask]

    def update_inventory(self, side, price, qty):

        if side == "buy":
            self.inventory += qty
            self.cash -= price * qty

        else:
            self.inventory -= qty
            self.cash += price * qty

    def pnl(self, mid_price):

        return self.cash + self.inventory * mid_price