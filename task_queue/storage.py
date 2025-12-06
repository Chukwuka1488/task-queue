from collections import deque
from datetime import datetime
from threading import Lock

from .models import Task, TaskStatus


class TaskQueue:
    def __init__(self):
        self._queue: deque[Task] = deque()
        self._lock = Lock()

    def add(self, task: Task) -> None:
        with self._lock:
            self._queue.append(task)

    def get_ready_task(self) -> Task | None:
        with self._lock:
            now = datetime.now()
            for task in self._queue:
                if task.status == TaskStatus.PENDING and task.next_retry_time <= now:
                    return task
        return None

    def remove(self, task_id: str) -> None:
        with self._lock:
            self._queue = deque(t for t in self._queue if t.id != task_id)

    def update(self, task: Task) -> None:
        with self._lock:
            for i, t in enumerate(self._queue):
                if t.id == task.id:
                    self._queue[i] = task
                    break
