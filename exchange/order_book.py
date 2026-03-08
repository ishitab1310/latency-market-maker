import heapq


class OrderBook:

    def __init__(self):

        self.bids = []
        self.asks = []

    def add_order(self, order):

        if order.price is None:
            return

        if order.side == "buy":

            heapq.heappush(
                self.bids,
                (-order.price, order.order_id, order)
            )

        else:

            heapq.heappush(
                self.asks,
                (order.price, order.order_id, order)
            )

    def best_bid(self):

        if not self.bids:
            return None

        return -self.bids[0][0]

    def best_ask(self):

        if not self.asks:
            return None

        return self.asks[0][0]