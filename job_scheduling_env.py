
class JobSchedulingEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        self.jobs = [3, 2, 4]   # processing times
        self.machines = [0, 0] # two machines
        self.time = 0
        self.completed = 0
        return None, {}

    def step(self, action):
        job_idx, machine_idx = action

        reward = -0.1

        if job_idx < len(self.jobs) and self.machines[machine_idx] == 0:
            self.machines[machine_idx] = self.jobs.pop(job_idx)
            reward = 1.0

        self.time += 1

        for i in range(len(self.machines)):
            if self.machines[i] > 0:
                self.machines[i] -= 1
                if self.machines[i] == 0:
                    self.completed += 1

        done = len(self.jobs) == 0 and all(m == 0 for m in self.machines)
        return None, reward, done, False, {}

    def get_makespan(self):
        return self.time
