from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Task API",
    description="""
A simple CRUD API built using FastAPI.

Features:
- Create Tasks
- Read Tasks
- Update Tasks
- Delete Tasks

Built for the FlyRank Backend AI Engineering Week 2 Assignment.
""",
    version="1.0.0",
)


# -----------------------------
# In-Memory Database
# -----------------------------
tasks = [
    {"id": 1, "title": "Learn FastAPI", "done": False},
    {"id": 2, "title": "Build CRUD API", "done": False},
    {"id": 3, "title": "Push project to GitHub", "done": False},
]


# -----------------------------
# Request Models
# -----------------------------
class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: str
    done: bool


# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/", summary="API Information")
def root():
    return {
        "name": "Task API",
        "version": "1.0.0",
        "endpoints": [
            "/health",
            "/tasks",
            "/tasks/{task_id}",
        ],
    }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health", summary="Health Check")
def health():
    return {
        "status": "ok"
    }


# -----------------------------
# READ
# -----------------------------
@app.get("/tasks", summary="Get All Tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}", summary="Get Task By ID")
def get_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )


# -----------------------------
# CREATE
# -----------------------------
@app.post("/tasks", status_code=201, summary="Create New Task")
def create_task(task: TaskCreate):

    if not task.title.strip():
        raise HTTPException(
            status_code=400,
            detail="Title cannot be empty"
        )

    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "done": False,
    }

    tasks.append(new_task)

    return new_task


# -----------------------------
# UPDATE
# -----------------------------
@app.put("/tasks/{task_id}", summary="Update Existing Task")
def update_task(task_id: int, updated_task: TaskUpdate):

    if not updated_task.title.strip():
        raise HTTPException(
            status_code=400,
            detail="Title cannot be empty"
        )

    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["done"] = updated_task.done
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )


# -----------------------------
# DELETE
# -----------------------------
@app.delete("/tasks/{task_id}", status_code=204, summary="Delete Task")
def delete_task(task_id: int):

    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(index)
            return

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )