class StrategyAgent:
    def __init__(self):
        self.strategy_map = {
            "SEQUENTIAL": "FIFO",
            "RANDOM": "LRU",
            "MIXED": "HYBRID"
        }
        self.weights = {
            "FIFO": 1.0,
            "LRU": 1.0,
            "HYBRID": 1.0
        }

    def select(self, pattern):
        return self.strategy_map.get(pattern, "FIFO")

    def adjust(self, feedback_agent):
        for strategy, score in feedback_agent.performance.items():
            self.weights[strategy] = 1 / (score + 1e-5)
