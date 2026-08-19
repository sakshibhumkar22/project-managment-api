from sqlalchemy.orm import Session
from src.schema.sprint import CreateSprint
from src.models.sprint import Sprint


def create_sprint(db:Session,sprint:CreateSprint):
    sprints=Sprint(**sprint.model_dump())
    db.add(sprints)
    db.commit()
    db.refresh(sprints)
    return sprints

def get_all_sprints(db:Session):
    return db.query(Sprint).all()

def get_sprint(db:Session, sprint_id):
    return db.query(Sprint).filter(Sprint.id==sprint_id).first()

def get_by_sprint_id(db:Session,project_id:int):
    return db.query(Sprint).filter(Sprint.project_id==project_id).first()

def get_active_sprint(db: Session, project_id: int):    
    return db.query(Sprint).filter_by(project_id=project_id,is_active=True).first()
    

def update_sprint(db:Session,sprint,data):
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(sprint,key,value)
    db.commit()
    db.refresh(sprint)
    return sprint


    