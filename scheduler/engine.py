import random

class SchedulerEngine:
    def run(self, requests, strategy):
        if strategy == "FIFO":
            return self.fifo(requests)
        elif strategy == "LRU":
            return self.lru(requests)
        else:
            return self.hybrid(requests)

    def fifo(self, requests):
        latency = sum(random.uniform(1, 3) for _ in requests)
        return latency

    def lru(self, requests):
        cache = set()
        latency = 0
        for r in requests:
            if r in cache:
                latency += 0.5
            else:
                latency += 2
                cache.add(r)
        return latency

    def hybrid(self, requests):
        latency = sum(random.uniform(0.8, 2.5) for _ in requests)
        return latency
