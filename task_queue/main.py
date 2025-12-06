from .api import app, task_queue
from .worker import start_worker


def main():
    start_worker(task_queue)
    app.run(host="0.0.0.0", port=5000)


if __name__ == "__main__":
    main()
