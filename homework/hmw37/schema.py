from pydantic import BaseModel, Field, model_validator
from enum import Enum
from datetime import date


class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class TaskCreateRequest(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    code: str = Field(pattern=r"^TASK-\d{3}$")
    priority: Priority
    status: TaskStatus = TaskStatus.TODO
    start_date: date
    due_date: date

    @model_validator(mode="after")
    def check_dates(self):
        if self.due_date < self.start_date:
            raise ValueError("Due date can't be before start date")

        return self