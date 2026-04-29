class FeedbackAgent:
    def __init__(self):
        self.performance = {
            "FIFO": 10,
            "LRU": 10,
            "HYBRID": 10
        }

    def update(self, strategy, latency):
        self.performance[strategy] = (
            0.8 * self.performance[strategy] + 0.2 * latency
        )
