from fastapi import HTTPException
from models.model import Task

tasks: list[Task] = []


# CREATE
def create_task(task: Task):
    for t in tasks:
        if t.task_id == task.task_id:
            raise HTTPException(
                status_code=400,
                detail="Task already exists"
            )

    tasks.append(task)

    return {
        "message": "Task added successfully",
        "task": task
    }


# READ ALL
def get_all_tasks(status: str = None):
    if status:
        return [
            t for t in tasks
            if t.status == status
        ]

    return tasks


# READ BY ID
def get_task(task_id: int):
    for t in tasks:
        if t.task_id == task_id:
            return t

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# UPDATE
def update_task(task_id: int, task: Task):
    for index, t in enumerate(tasks):
        if t.task_id == task_id:

            if task.task_id != task_id:
                raise HTTPException(
                    status_code=400,
                    detail="Task ID cannot be changed"
                )

            tasks[index] = task

            return {
                "message": "Task updated successfully",
                "task": task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# DELETE
def delete_task(task_id: int):
    for t in tasks:
        if t.task_id == task_id:
            tasks.remove(t)

            return {
                "message": "Task deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )