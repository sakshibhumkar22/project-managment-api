from sqlalchemy.orm import Session
from src.schema.project import CreateProject
from src.models.project import Project


def create_project(db:Session,proj:CreateProject):
    project=Project(**proj.model_dump())
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

def get_project_by_name(db:Session,proj_name):
    return db.query(Project).filter(Project.name==proj_name).first()


def get_all_projects(db:Session):
    return db.query(Project).all()

def get_project_by_id(db:Session, proj_id:int):
    return db.query(Project).filter(Project.id==proj_id).first()

def update_project(db:Session,project,data):
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(project,key,value)
    db.commit()
    db.refresh(project)
    return project

def delete_project(db:Session,project:Project):
    project.is_deleted=True
    db.commit()
    return project

