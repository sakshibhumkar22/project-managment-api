from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException,APIRouter
from src.db.session import get_db
from typing import List
from src.schema.workspace import CreateWorkspace, WorkspaceResponse, UpdateWorkspace
from src.service.workspace import create_workspace_service, get_all_workspace_service,get_workspace_service,update_workspace_service,soft_delete_service
from src.custom_exception.exceptions import WorkspaceAlreadyExists,WorkspaceDoesNotExists
from src.utils.required_role import required_role

router=APIRouter(prefix="/workspaces", tags=["workspaces"])

@router.post("/", response_model=WorkspaceResponse)
def create_workspace(space:CreateWorkspace,db:Session=Depends(get_db),user=Depends(required_role(['OWNER']))):
    try:
        return create_workspace_service(db,space)
    except WorkspaceAlreadyExists:
        raise HTTPException(status_code=409, detail="Workspace exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=List[WorkspaceResponse])
def get_all_workspace(db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return get_all_workspace_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/{workspace_id}",response_model=WorkspaceResponse)
def get_workspace(workspace_id:int, db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return get_workspace_service(db,workspace_id)
    except WorkspaceDoesNotExists:
        raise HTTPException(status_code=404, detail="Workspace does not exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/{workspace_id}", response_model=WorkspaceResponse)
def update_workspace(workspace_id,data:UpdateWorkspace,db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return update_workspace_service(db,workspace_id,data)
    except WorkspaceDoesNotExists:
        raise HTTPException(status_code=404, detail="Workspace does not exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.delete("/{workspace_id}")
def delete_workspace(workspace_id:int, db:Session=Depends(get_db),user=Depends(required_role(['OWNER']))):
    try:
        return soft_delete_service(db,workspace_id)
    except WorkspaceDoesNotExists:
        raise HTTPException(status_code=404, detail="Workspace does not exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
    