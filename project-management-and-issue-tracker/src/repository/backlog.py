from sqlalchemy.orm import Session
from src.models.issues import Issue


def get_all_backlogs(db:Session,project_id: int):
    return db.query(Issue).filter(Issue.project_id==project_id, Issue.status!="DONE").all()
    
