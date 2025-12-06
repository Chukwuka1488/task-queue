from flask import Flask, request, jsonify
from pydantic import ValidationError

from .models import Task, TaskRequest
from .storage import TaskQueue

app = Flask(__name__)
task_queue = TaskQueue()


@app.post("/tasks")
def submit_task():
    try:
        task_request = TaskRequest(**request.json)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400

    task = Task.from_request(task_request)
    task_queue.add(task)

    return jsonify({"task_id": task.id}), 200
