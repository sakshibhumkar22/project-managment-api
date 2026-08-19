from sqlalchemy.orm import Session
from src.models.workspace import WorkSpace
from src.schema.workspace import CreateWorkspace

def create_workspace(db:Session, space:CreateWorkspace):
    workspace=WorkSpace(**space.model_dump())
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    return workspace

def get_workspace_by_name(db:Session,org_id:int ,workspace_name:str):
    return db.query(WorkSpace).filter(WorkSpace.name==workspace_name,
                                      WorkSpace.organization_id==org_id).first()

def get_all_workspace(db:Session):
    return db.query(WorkSpace).all()

def get_workspace(db:Session, workspace_id:int):
    return db.query(WorkSpace).filter(WorkSpace.id==workspace_id).first()

def update_workspace(db:Session,space,data):
    for key,value in data.model_dump(exclude_unset=True).items():
        setattr(space,key,value)
    db.commit()
    db.refresh(space)
    return space

def soft_delete_workspace(db:Session, workspace:WorkSpace):
    workspace.is_deleted=True
    db.commit()
    return workspace



