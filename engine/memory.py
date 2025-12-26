import time


class VaultMemory:
    def __init__(self):
        self.logs = {}

    def _ensure(self, level, difficulty):
        if level not in self.logs:
            self.logs[level] = {}

        if difficulty not in self.logs[level]:
            self.logs[level][difficulty] = {
                "start_time": None,
                "attempts": 0,
                "hints": 0,
                "completed": False,
                "time_taken": 0.0,
                "exam_mode": False
            }

    def start(self, level, difficulty, exam_mode=False):
        self._ensure(level, difficulty)

        # only set start_time if not already running
        if self.logs[level][difficulty]["start_time"] is None:
            self.logs[level][difficulty]["start_time"] = time.time()

        self.logs[level][difficulty]["exam_mode"] = exam_mode

    def attempt(self, level, difficulty):
        self._ensure(level, difficulty)
        self.logs[level][difficulty]["attempts"] += 1

    def hint(self, level, difficulty):
        self._ensure(level, difficulty)
        self.logs[level][difficulty]["hints"] += 1

    def finish(self, level, difficulty):
        self._ensure(level, difficulty)
        entry = self.logs[level][difficulty]

        if entry["start_time"] is not None:
            entry["time_taken"] += time.time() - entry["start_time"]

        entry["completed"] = True
        entry["start_time"] = None
