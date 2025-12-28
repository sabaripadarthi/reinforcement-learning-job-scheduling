from job_scheduling_env import JobSchedulingEnv

class FIFOScheduler:
    def __init__(self, env):
        self.env = env

    def run(self):
        _, _ = self.env.reset()
        done = False
        reward_sum = 0

        while not done:
            action = (0, 0)  # first job
            _, reward, done, _, _ = self.env.step(action)
            reward_sum += reward

        return {
            "algo": "FIFO",
            "makespan": self.env.get_makespan(),
            "reward": reward_sum,
            "completed": self.env.completed
        }


class SJFScheduler:
    def __init__(self, env):
        self.env = env

    def run(self):
        _, _ = self.env.reset()
        done = False
        reward_sum = 0

        while not done:
            if self.env.jobs:
                shortest = min(range(len(self.env.jobs)),
                               key=lambda i: self.env.jobs[i])
                action = (shortest, 0)
            else:
                action = (0, 0)

            _, reward, done, _, _ = self.env.step(action)
            reward_sum += reward

        return {
            "algo": "SJF",
            "makespan": self.env.get_makespan(),
            "reward": reward_sum,
            "completed": self.env.completed
        }
