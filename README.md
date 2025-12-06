# Task Queue

A simple HTTP-based task queue in Python with retry support.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python -m task_queue.main
```

## Usage

Submit a task:

```bash
curl -X POST http://localhost:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"payload": {"key": "value"}, "endpoint_url": "http://example.com/webhook"}'
```

Returns `{"task_id": "..."}` with status 200 on success.

## Behavior

- Worker invokes `endpoint_url` with `payload`
- If consumer returns 200: task complete
- If not 200: retry with exponential backoff (2s, 4s, 8s, 16s, 32s)
- Max 5 retries
