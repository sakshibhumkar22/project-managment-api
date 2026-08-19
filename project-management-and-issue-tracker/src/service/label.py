from sqlalchemy.orm import Session
from src.schema.label import CreateLabels
from src.custom_exception.exceptions import LabelNotFound, LabelAlreadyExists
from src.repository.label import create_label, get_all_labels,get_label_by_name, get_label

def create_label_service(db:Session, labels:CreateLabels):
    existing=get_label_by_name(db, labels.name,labels.project_id)
    if existing:
        raise LabelAlreadyExists(status_code=409, details="Label already exists")
    return create_label(db,labels)

def get_all_labels_service(db:Session):
    return get_all_labels(db)

def get_label_service(db:Session, project_id:int):
    existing=get_label(db,project_id)
    if not existing:
        raise LabelNotFound(status_code=404, details="Label not found")
    return existing

