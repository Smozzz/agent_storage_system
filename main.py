from agents.workload_agent import WorkloadAgent
from agents.strategy_agent import StrategyAgent
from agents.feedback_agent import FeedbackAgent
from scheduler.engine import SchedulerEngine

import random

def generate_requests(n=200):
    return [random.randint(0, 100) for _ in range(n)]

def main():
    requests = generate_requests()

    workload_agent = WorkloadAgent()
    strategy_agent = StrategyAgent()
    feedback_agent = FeedbackAgent()
    scheduler = SchedulerEngine()

    for i in range(0, len(requests), 20):
        batch = requests[i:i+20]

        pattern = workload_agent.analyze(batch)
        strategy = strategy_agent.select(pattern)

        latency = scheduler.run(batch, strategy)

        feedback_agent.update(strategy, latency)
        strategy_agent.adjust(feedback_agent)

        print(f"[Batch {i//20}] Pattern={pattern}, Strategy={strategy}, Latency={latency:.2f}")

if __name__ == "__main__":
    main()
