class WorkloadAgent:
    def analyze(self, requests):
        sequential = 0
        for i in range(1, len(requests)):
            if abs(requests[i] - requests[i-1]) <= 1:
                sequential += 1

        ratio = sequential / len(requests)

        if ratio > 0.6:
            return "SEQUENTIAL"
        elif ratio < 0.2:
            return "RANDOM"
        else:
            return "MIXED"
