from sqlalchemy.orm import Session
from src.models.labels import Labels
from src.schema.label import CreateLabels

def create_label(db:Session, labels:CreateLabels):
    label=Labels(**labels.model_dump())
    db.add(label)
    db.commit()
    db.refresh(label)
    return label

def get_all_labels(db:Session):
    return db.query(Labels).all()

def get_label_by_name(db:Session,name:str, project_id:int):
    return db.query(Labels).filter(Labels.name==name, Labels.project_id==project_id).first()


def get_label(db:Session, project_id:int):
    return db.query(Labels).filter(Labels.project_id==project_id).first()

