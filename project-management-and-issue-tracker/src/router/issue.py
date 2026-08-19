from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from typing import List
from src.schema.issues import CreateIssue, ResponseIssue, UpdateIssue
from src.custom_exception.exceptions import ProjectNotFound, IssueNotFound
from src.service.issue import  create_issue_service,get_issue_service,get_all_issues_service,delete_issue_service, update_issue_service, move_issues_service
from src.utils.required_role import required_roles


router=APIRouter(prefix="/issues", tags=["issues"])

@router.post("/", response_model= ResponseIssue)
def create_issue(data:CreateIssue, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER','REPORTER']))):
    try:
        return create_issue_service(db,data)
    except ProjectNotFound:
        raise HTTPException(status_code=404, detail="Project not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@router.get("/", response_model=List[ResponseIssue])
def get_all_issue(db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER','VIEWER']))):
    try:
        return get_all_issues_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/{issue_id}", response_model=ResponseIssue)
def get_issue(issue_id, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER','VIEWER']))):
    try:
        return get_issue_service(db,issue_id)
    except IssueNotFound:
        raise HTTPException(status_code=404, detail="Issue not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@ router.patch("/", response_model=ResponseIssue)
def update_issue(issue_id, data:UpdateIssue, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):
    try:
        return update_issue_service(db, issue_id, data)
    except IssueNotFound:
        raise HTTPException(status_code=404, detail="Issue not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.delete("/{issue_id}")
def delete_issue(issue_id,db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN']))):
    try:
        return delete_issue_service(db, issue_id)
    except IssueNotFound:
        raise HTTPException(status_code=404, detail="Issue not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 
    
@router.patch("/move")
def move_issue_board_column(issue_id: int, column_id: int, db: Session = Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER']))):   
    try: 
        return move_issues_service(db, issue_id, column_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 
    


