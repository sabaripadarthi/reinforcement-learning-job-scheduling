from job_scheduling_env import JobSchedulingEnv
from heuristic_schedulers import FIFOScheduler, SJFScheduler

results = []

for Scheduler in [FIFOScheduler, SJFScheduler]:
    env = JobSchedulingEnv()
    agent = Scheduler(env)
    results.append(agent.run())

print("RESULTS")
print("-------")
for r in results:
    for k, v in r.items():
        print(f"{k}: {v}")
    print()
