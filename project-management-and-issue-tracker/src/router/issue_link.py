from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from typing import List
from src.schema.issue_link import CreateIssueLink, IssueLinkResponse
from src.custom_exception.exceptions import IssueLinkAlreadyExists,IssueLinkNotFound
from src.service.issue_link import create_issue_link_service,get_all_issue_link_service,get_issue_link_service
from src.utils.required_role import required_roles

router=APIRouter(prefix="/issue_link", tags=["issue_link"])

@router.post("/", response_model=IssueLinkResponse)
def create_issue_link(issue_link:CreateIssueLink, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return create_issue_link_service(db,issue_link)
    except IssueLinkAlreadyExists:
        raise HTTPException(status_code=404, detail="Issue link already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=List[IssueLinkResponse])
def get_all_issue_link(db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return get_all_issue_link_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/{issue_link_id}", response_model=IssueLinkResponse)
def get_issue_link(issue_link_id, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return get_issue_link_service(db, issue_link_id)
    except IssueLinkNotFound:
        raise HTTPException(status_code=404, detail="Issue link not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    