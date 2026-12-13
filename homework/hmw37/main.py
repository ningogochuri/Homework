from fastapi import FastAPI
from typing import Optional
from schema import TaskCreateRequest, Priority, TaskStatus


app = FastAPI()

tasks = []


@app.post("/tasks")
async def create_task(data: TaskCreateRequest):
    tasks.append(data.model_dump())

    return {
        "message": "Task created successfully!",
        "task": data
    }


@app.get("/tasks")
async def get_tasks(
    priority: Optional[Priority] = None,
    status: Optional[TaskStatus] = None
):
    filtered_tasks = tasks

    if priority:
        filtered_tasks = [
            task for task in filtered_tasks
            if task["priority"] == priority.value
        ]

    if status:
        filtered_tasks = [
            task for task in filtered_tasks
            if task["status"] == status.value
        ]

    return filtered_tasks


@app.get("/priorities")
async def get_priorities():
    return Priority.__members__


@app.get("/statuses")
async def get_statuses():
    return TaskStatus.__members__