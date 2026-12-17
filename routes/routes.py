from fastapi import APIRouter
from models.model import Task
import controllers.controller as controller

router = APIRouter()


# CREATE
@router.post("/tasks")
def add_task(task: Task):
    return controller.create_task(task)


# READ ALL
@router.get("/tasks")
def get_tasks(status: str = None):
    return controller.get_all_tasks(status)


# READ BY ID
@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    return controller.get_task(task_id)


# UPDATE
@router.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    return controller.update_task(task_id, task)


# DELETE
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    return controller.delete_task(task_id)