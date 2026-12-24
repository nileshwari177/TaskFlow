
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel,Field
from enum import Enum

app = FastAPI()

class TaskStatus(str, Enum):
    PENDING = "Pending"
    COMPLETED = "Completed"
    IN_PROGRESS = "In Progress"

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    description: str = Field(
        default="No description provided",
        max_length=200
    )
    status: TaskStatus = TaskStatus.PENDING

class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=50)
    description: str | None = Field(default=None, min_length=5, max_length=200)
    status: TaskStatus | None = None

# Store tasks in a list
tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "description": "Practice Python basics",
        "status": TaskStatus.COMPLETED
    },
    {
        "id": 2,
        "title": "Learn FastAPI",
        "description": "Build REST APIs",
        "status": TaskStatus.PENDING
    },
    {
        "id": 3,
        "title": "Learn Docker",
        "description": "Understand containers",
        "status": TaskStatus.PENDING
    }
]

@app.get("/")
def home():
    return {"message": "Welcome to TaskFlow API!"}

@app.get("/about")
def about():
    return {
        "project": "TaskFlow",
        "description": "Task Management REST API",
        "version": "1.0"
    }

# Return all tasks
@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks}

# Return one task using its ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(status_code=404, detail="Task not found")

@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):

    new_task = {
        "id": max(t["id"] for t in tasks) + 1,
        "title": task.title,
        "description": task.description,
        "status": task.status
    }

    tasks.append(new_task)

    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskCreate):
    for task in tasks:
        if task["id"]==task_id:
            task["title"]=updated_task.title
            task["description"]=updated_task.description
            task["status"]=updated_task.status
            return task

    raise HTTPException(status_code=404, detail="Task not found")


@app.patch("/tasks/{task_id}")
def partial_update_task(task_id: int, updated_task: TaskUpdate):

    for task in tasks:
        if task["id"] == task_id:

            update_data = updated_task.model_dump(exclude_unset=True)

            task.update(update_data)

            return task

    raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {
                "message": "Task deleted successfully",
                "task":task
            }

    raise HTTPException(status_code=404, detail="Task not found")

