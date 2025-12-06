import time
from datetime import datetime, timedelta
from threading import Thread

import requests

from .models import Task, TaskStatus
from .storage import TaskQueue

MAX_RETRIES = 5
POLL_INTERVAL = 1


def calculate_backoff(retry_count: int) -> timedelta:
    return timedelta(seconds=2**retry_count)


def execute_task(task: Task) -> bool:
    try:
        response = requests.post(str(task.endpoint_url), json=task.payload, timeout=30)
        return response.status_code == 200
    except requests.RequestException:
        return False


def process_task(task: Task, queue: TaskQueue) -> None:
    success = execute_task(task)

    if success:
        queue.remove(task.id)
    else:
        task.retry_count += 1
        if task.retry_count >= MAX_RETRIES:
            task.status = TaskStatus.FAILED
        else:
            task.next_retry_time = datetime.now() + calculate_backoff(task.retry_count)
        queue.update(task)


def worker_loop(queue: TaskQueue) -> None:
    while True:
        task = queue.get_ready_task()
        if task:
            process_task(task, queue)
        else:
            time.sleep(POLL_INTERVAL)


def start_worker(queue: TaskQueue) -> Thread:
    thread = Thread(target=worker_loop, args=(queue,), daemon=True)
    thread.start()
    return thread
