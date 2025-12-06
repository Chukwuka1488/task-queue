from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field, HttpUrl


class TaskStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


class TaskRequest(BaseModel):
    payload: dict[str, Any]
    endpoint_url: HttpUrl


class Task(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    payload: dict[str, Any]
    endpoint_url: HttpUrl
    status: TaskStatus = TaskStatus.PENDING
    retry_count: int = 0
    next_retry_time: datetime = Field(default_factory=datetime.now)

    @classmethod
    def from_request(cls, request: TaskRequest) -> "Task":
        return cls(payload=request.payload, endpoint_url=request.endpoint_url)
