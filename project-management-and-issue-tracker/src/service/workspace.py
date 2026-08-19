from sqlalchemy.orm import Session
from src.repository.workspace import create_workspace,get_all_workspace,get_workspace,update_workspace,soft_delete_workspace, get_workspace_by_name
from src.schema.workspace import CreateWorkspace
from src.custom_exception.exceptions import WorkspaceAlreadyExists,WorkspaceDoesNotExists

def create_workspace_service(db:Session,space:CreateWorkspace):
    existing=get_workspace_by_name(db,space.organization_id,space.name)
    if existing:
        raise WorkspaceAlreadyExists(status_code=401, details="Workspace already exists for that organization")
    return create_workspace(db,space)

def get_all_workspace_service(db:Session):
    return get_all_workspace(db)


def get_workspace_service(db:Session, workspace_id):
    existing=get_workspace(db,workspace_id)
    if not existing:
        raise WorkspaceDoesNotExists(status_code=404, details="Workspace does not exists")
    return existing

def update_workspace_service(db:Session,workspace_id,data):
    space=get_workspace(db,workspace_id)
    if not space:
        raise WorkspaceDoesNotExists(status_code=404, details="Workspace does not exists")
    return update_workspace(db,space,data)

def soft_delete_service(db:Session,workspace_id):
    workspace=get_workspace(db,workspace_id)
    if not workspace:
        raise WorkspaceDoesNotExists(status_code=404, details="Workspace does not exists")
    soft_delete_workspace(db,workspace)
    return {"message": "Workspace deleted"}


    
