from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.tasks import TaskCreate, TaskUpdate
from app.services import tasks as task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/")
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = task_service.create_task(db, task)
    return {"message": "Task created successfully", "task": new_task}

@router.get("/")
def get_tasks(db: Session = Depends(get_db)):
    return task_service.get_all_tasks(db)

@router.get("/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = task_service.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{task_id}")
def update_task(task_id: int, data: TaskCreate, db: Session = Depends(get_db)):
    task = task_service.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    updated = task_service.update_task(db, task, data.model_dump())
    return {"message": "Task updated successfully", "task": updated}

@router.patch("/{task_id}")
def partial_update_task(task_id: int, data: TaskUpdate, db: Session = Depends(get_db)):
    task = task_service.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    updated = task_service.update_task(db, task, data.model_dump(exclude_unset=True))
    return {"message": "Task updated successfully", "task": updated}

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = task_service.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task_service.delete_task(db, task)
    return {"message": "Task deleted successfully"}
