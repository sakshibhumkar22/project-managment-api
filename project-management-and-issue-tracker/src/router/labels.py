from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from typing import List
from src.service.label import create_label_service, get_all_labels_service, get_label_service
from src.schema.label import CreateLabels, LabelResponse
from src.custom_exception.exceptions import LabelNotFound, LabelAlreadyExists
from src.utils.required_role import required_roles
router=APIRouter(prefix="/labels", tags=["labels"])

@router.post("/", response_model=LabelResponse)
def create_label(labels:CreateLabels, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return create_label_service(db, labels)
    except LabelAlreadyExists:
        raise HTTPException(status_code=409, detail="Label already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=List[LabelResponse])
def get_all_labels(db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return get_all_labels_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=LabelResponse)
def get_label(project_id:int, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return get_label_service(db,project_id)
    except LabelNotFound:
        raise HTTPException(status_code=404, detail="Label not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
