from sqlalchemy.orm import Session
from src.repository.project import create_project, get_all_projects, get_project_by_id,update_project,delete_project, get_project_by_name
from src.schema.project import CreateProject
from src.custom_exception.exceptions import ProjectAlreadyExists,ProjectNotFound


def create_project_service(db:Session,proj:CreateProject):
    existing=get_project_by_name(db,proj.name)
    if existing:
        raise ProjectAlreadyExists(status_code=409, details="Project already exists")
    return create_project(db,proj)


def get_all_project_service(db:Session):
    return get_all_projects(db)

def get_project_by_id_service(db:Session,proj_id:int):
    existing=get_project_by_id(db,proj_id)
    if not existing:
        raise ProjectNotFound(status_code=404, details="Project not found")
    return existing

def update_project_service(db:Session,proj_id,data):
    project=get_project_by_id(db,proj_id)
    if not project:
        raise ProjectNotFound(status_code=404, details="Project not found")
    return update_project(db,project,data)

def delete_project_service(db:Session,proj_id:int):
    proj=get_project_by_id(db,proj_id)
    if not proj:
        raise ProjectNotFound(status_code=404, details="Project not found")
    delete_project(db,proj)
    return {"message":"Project deleted"}


