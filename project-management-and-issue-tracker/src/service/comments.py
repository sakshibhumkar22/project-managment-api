from sqlalchemy.orm import Session
from src.schema.comments import CreateCommnets
from src.custom_exception.exceptions import IssueNotFound,CommentNotFound
from src.repository.comments import  create_comments, get_comment_by_id,check_if_issue_exists,edit_comment,delte_comment

def create_comment_service(db:Session, comment:CreateCommnets):
    existing=check_if_issue_exists(db,comment.issue_id)
    if not existing:
        raise IssueNotFound(status_code=404, details="Issue not found")
    return create_comments(db, comment)

def edit_comment_service(db:Session, comment_id, data):
    comment=get_comment_by_id(db,comment_id)
    if not comment:
        raise CommentNotFound(status_code=404, details="Comment id not found")
    return edit_comment(db,comment,data)

def delete_comment_service(db:Session, comment_id:int):
    comment=get_comment_by_id(db,comment_id)
    if not comment:
        raise CommentNotFound(status_code=404, details="Comment id not found")
    delte_comment(db,comment)
    return{"message": "Comment deleted"}
