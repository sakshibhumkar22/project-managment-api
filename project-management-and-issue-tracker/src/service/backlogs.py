from sqlalchemy.orm import Session
from src.repository.backlog import get_all_backlogs

def show_backlogs_service(db:Session, project_id):
    return get_all_backlogs(db, project_id)
