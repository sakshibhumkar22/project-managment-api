from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from typing import List
from src.schema.sprint import CreateSprint, SprintResponse, UpdateSprint
from src.schema.issues import ResponseIssue
from src.service.backlogs import show_backlogs_service
from src.custom_exception.exceptions import SprintAlreadyExists, SprintNotFound
from src.utils.required_role import required_roles
from src.service.sprint import (
    create_sprint_service,
    get_all_sprints_service,
    get_by_sprint_id_service,
    update_sprint_service,
    
)

router = APIRouter(prefix="/sprints", tags=["sprints"])


@router.post("/", response_model=SprintResponse)
def create_sprint(sprint: CreateSprint, db: Session = Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN']))):
    try:
        return create_sprint_service(db, sprint)
    except SprintAlreadyExists:
        raise HTTPException(status_code=404, detail="Sprint already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/all", response_model=List[SprintResponse])
def get_all_sprints(db: Session = Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return get_all_sprints_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{project_id}", response_model=SprintResponse)
def get_active_sprint_by_id(project_id, db: Session = Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return get_by_sprint_id_service(db, project_id)
    except SprintNotFound:
        raise HTTPException(status_code=404, detail="Sprint not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{sprint_id}", response_model=SprintResponse)
def update_project(sprint_id, data: UpdateSprint, db: Session = Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN']))):
    try:
        return update_sprint_service(db, sprint_id, data)
    except SprintNotFound:
        raise HTTPException(status_code=404, detail="Sprint not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=List[ResponseIssue])
def show_backlog(project_id,db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return show_backlogs_service(db,project_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))