# Starter Code for FastAPI REST API Assignment

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()


class Task(BaseModel):
    id: int
    title: str
    completed: bool = False


tasks: list[Task] = []


@app.post("/tasks")
def create_task(title: str):
    # TODO: Create a Task and add it to the tasks list.
    pass


@app.get("/tasks")
def list_tasks():
    # TODO: Return all tasks.
    pass


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    # TODO: Find and return the matching task.
    pass


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    # TODO: Replace the matching task and return the updated task.
    pass
