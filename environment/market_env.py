from exchange.matching_engine import MatchingEngine
from environment.latency_model import LatencyModel


class MarketEnv:

    def __init__(self):

        self.engine = MatchingEngine()

        self.latency_model = LatencyModel()

        self.pending_orders = []

        self.time = 0

        self.price = 100

    def step(self, order):

        latency = self.latency_model.sample()

        execution_time = self.time + latency

        self.pending_orders.append((execution_time, order))

        self.time += 1

        executed = []

        for t, o in self.pending_orders:

            if t <= self.time:

                trade = self.engine.process_order(o)

                if trade is not None:
                    self.price = trade

                executed.append((t, o))

        for e in executed:
            self.pending_orders.remove(e)

        return self.price