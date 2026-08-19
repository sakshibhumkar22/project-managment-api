from sqlalchemy.orm import Session
from src.repository.sprint import create_sprint, get_all_sprints,get_by_sprint_id,get_sprint, update_sprint,get_active_sprint
from src.custom_exception.exceptions import SprintAlreadyExists,SprintNotFound
from src.schema.sprint import CreateSprint



def create_sprint_service(db:Session, sprint:CreateSprint):
    return create_sprint(db,sprint)

def get_all_sprints_service(db:Session):
    return get_all_sprints(db)

def get_by_sprint_id_service(db:Session, project_id):
    existing=get_by_sprint_id(db,project_id)
    if not existing:
        raise SprintNotFound(status_code=404, details="Sprint not found")
    return existing

def update_sprint_service(db:Session,sprint_id,data):
    sprint=get_sprint(db,sprint_id)
    if not sprint:
        raise SprintNotFound(status_code=404, details="Sprint not found")
    return update_sprint(db, sprint, data)


