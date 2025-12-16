from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Task(BaseModel):
    id: str
    title: str
    completed: bool = False

tasks: List[Task] = []

@app.get("/api/tasks")
def list_tasks():
    return tasks

@app.post("/api/tasks")
def add_task(title: str):
    task = Task(id=str(uuid.uuid4()), title=title)
    tasks.append(task)
    return task

@app.put("/api/tasks/{task_id}")
def toggle_task(task_id: str):
    for task in tasks:
        if task.id == task_id:
            task.completed = not task.completed
            return task
    return {"error": "Task not found"}

@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: str):
    global tasks
    tasks = [t for t in tasks if t.id != task_id]
    return {"status": "deleted"}

# Serve frontend
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
