from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from src.service.project import create_project_service, get_all_project_service, get_project_by_id_service,update_project_service, delete_project_service
from src.schema.project import CreateProject, UpdateProject, ProjectResponse
from src.custom_exception.exceptions import ProjectAlreadyExists,ProjectNotFound
from typing import List
from src.utils.required_role import required_role


router=APIRouter(prefix="/projects", tags=["projects"])

@router.post("/", response_model=ProjectResponse)
def create_project(proj:CreateProject, db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return create_project_service(db,proj)
    except ProjectAlreadyExists:
        raise HTTPException(status_code=409, details="Project already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=List[ProjectResponse])
def get_all_projects(db:Session=Depends(get_db),user=Depends(required_role(['OWNER']))):
    try:
        return  get_all_project_service(db)
    except ProjectNotFound:
        raise HTTPException(status_code=404, detail="Project not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@router.get("/{proj_id}", response_model=ProjectResponse)
def get_project_by_id(proj_id, db:Session=Depends(get_db),user=Depends(required_role(['OWNER']))):
    try:
        return get_project_by_id_service(db,proj_id)
    except ProjectNotFound:
        raise HTTPException(status_code=404, detail="Project not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/{proj_id}", response_model=ProjectResponse)
def update_project(proj_id,data:UpdateProject,db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return update_project_service(db,proj_id,data)
    except ProjectNotFound:
        raise HTTPException(status_code=404, detail="Project not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.delete("/{proj_id}")
def delete_project(proj_id:int, db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return delete_project_service(db,proj_id)
    except ProjectNotFound:
        raise HTTPException(status_code=404, detail="Project not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
    