from sqlalchemy.orm import Session
from src.models.comments import Comment
from src.schema.comments import CreateCommnets
from src.models.issues import Issue

def create_comments(db:Session, comment:CreateCommnets):
    comm=Comment(**comment.model_dump())
    db.add(comm)
    db.commit()
    db.refresh(comm)
    return comm

def get_all_comments(db:Session):
    return db.query(Comment).all()


def get_comment_by_id(db:Session, comment_id:int):
    return db.query(Comment).filter(Comment.id==comment_id).first()

def check_if_issue_exists(db:Session,issue_id:int):
    return db.query(Issue).filter(Issue.id==issue_id).first()

def edit_comment(db:Session, comment, data):
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(comment,key,value)
    db.commit()
    db.refresh(comment)
    return comment

def delte_comment(db:Session,comment:Comment):
    db.delete(comment)
    db.commit()
    

