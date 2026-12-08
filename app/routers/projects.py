from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.projects import ProjectCreate, ProjectUpdate
from app.services import projects as project_service

router = APIRouter(prefix="/projects", tags=["Projects"])

@router.post("/")
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    new_project = project_service.create_project(db, project)
    return {"message": "Project created successfully", "project": new_project}

@router.get("/")
def get_projects(db: Session = Depends(get_db)):
    return project_service.get_all_projects(db)

@router.get("/{project_id}")
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = project_service.get_project_by_id(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.put("/{project_id}")
def update_project(project_id: int, data: ProjectCreate, db: Session = Depends(get_db)):
    project = project_service.get_project_by_id(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    updated = project_service.update_project(db, project, data.model_dump())
    return {"message": "Project updated successfully", "project": updated}

@router.patch("/{project_id}")
def partial_update_project(project_id: int, data: ProjectUpdate, db: Session = Depends(get_db)):
    project = project_service.get_project_by_id(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    updated = project_service.update_project(db, project, data.model_dump(exclude_unset=True))
    return {"message": "Project updated successfully", "project": updated}

@router.delete("/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = project_service.get_project_by_id(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    project_service.delete_project(db, project)
    return {"message": "Project deleted successfully"}
