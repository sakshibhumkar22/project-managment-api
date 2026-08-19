from fastapi import Depends, HTTPException, APIRouter
from src.db.session import get_db
from sqlalchemy.orm import Session
from src.service.project_member import assign_project_member_service, get_member_by_id_service,get_all_member_service,update_member_service
from src.custom_exception.exceptions import ProjectMemberAlreadyExists, ProjectMemberNotFound
from src.schema.project_member import CreateProjectMember, UpdateProjectMember, ProjectMemberResponse
from src.utils.enum import ProjectMemberRole
from typing import List
from src.utils.required_role import required_role

router=APIRouter(prefix="/project_members", tags=["project_members"])

@router.post("/", response_model=ProjectMemberResponse)
def assign_project_members(user_id,proj_id,role:ProjectMemberRole, db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return assign_project_member_service(db,user_id,proj_id,role)
    except ProjectMemberAlreadyExists:
        raise HTTPException(status_code=409, detail="Project member already exists")
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.get("/", response_model=List[ProjectMemberResponse])
def get_all_member(db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return get_all_member_service(db)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.get("/{user_id}{proj_id}", response_model=ProjectMemberResponse)
def get_project_member_by_id(user_id,proj_id, db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return get_member_by_id_service(db, user_id,proj_id)
    except ProjectMemberNotFound:
        raise HTTPException(status_code=404, detail="Project member not found")
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.patch("/{user_id}{proj_id}", response_model=UpdateProjectMember)
def update_project_member(user_id,proj_id,db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return update_member_service(db,user_id,proj_id)
    except ProjectMemberNotFound:
        raise HTTPException(status_code=404, detail="Project member not found")
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
    