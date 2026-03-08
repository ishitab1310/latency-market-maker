import random


class ReplayBuffer:

    def __init__(self, size=10000):

        self.buffer = []
        self.size = size

    def add(self, exp):

        self.buffer.append(exp)

        if len(self.buffer) > self.size:
            self.buffer.pop(0)

    def sample(self, batch):

        return random.sample(self.buffer, batch)