import random


class LatencyModel:

    def __init__(self,
                 mean_latency_ms=5,
                 jitter_ms=2):

        self.mean = mean_latency_ms
        self.jitter = jitter_ms

    def sample(self):

        latency = random.gauss(self.mean, self.jitter)

        if latency < 0:
            latency = 0

        return latency