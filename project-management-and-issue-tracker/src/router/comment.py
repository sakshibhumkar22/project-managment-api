from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from src.schema.comments import CreateCommnets, CommentResponse, UpdateComments
from src.custom_exception.exceptions import IssueNotFound,CommentNotFound
from src.utils.required_role import required_roles
from src.service.comments import create_comment_service, edit_comment_service,delete_comment_service

router=APIRouter(prefix="/comments", tags=["comments"])

@router.post("/", response_model=CommentResponse)
def create_comment(comment:CreateCommnets,db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER','TESTER','REPORTER']))):
    try:
        return create_comment_service(db,comment)
    except IssueNotFound:
        raise HTTPException(status_code=404, detail="Issue not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/{comment_id}", response_model=CommentResponse)
def edit_comment(comment_id,data:UpdateComments, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER','TESTER','REPORTER']))):
    try:
        return edit_comment_service(db,comment_id,data)
    except CommentNotFound:
        raise HTTPException(status_code=404, detail="Comment id not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.delete("/{comment_id}")
def delelte_comment(comment_id, db:Session=Depends(get_db),user=Depends(required_roles(['PROJECT_ADMIN','DEVELOPER','TESTER','REPORTER']))):
    try:
        return delete_comment_service(db,comment_id)
    except CommentNotFound:
        raise HTTPException(status_code=404, detail="Comment id not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))