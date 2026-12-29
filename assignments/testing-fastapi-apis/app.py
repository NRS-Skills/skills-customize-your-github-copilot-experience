# FastAPI task API for the pytest assignment

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()


class TaskInput(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: str
    completed: bool


class Task(TaskUpdate):
    id: int


tasks: dict[int, Task] = {}


@app.post("/tasks")
def create_task(task_input: TaskInput) -> Task:
    task_id = max(tasks, default=0) + 1
    task = Task(id=task_id, title=task_input.title, completed=False)
    tasks[task_id] = task
    return task


@app.get("/tasks")
def list_tasks() -> list[Task]:
    return list(tasks.values())


@app.get("/tasks/{task_id}")
def get_task(task_id: int) -> Task:
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskUpdate) -> Task:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    task = Task(id=task_id, title=updated_task.title, completed=updated_task.completed)
    tasks[task_id] = task
    return task
