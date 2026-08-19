from sqlalchemy.orm import Session
from src.models.issue_link import IssueLink
from src.schema.issue_link import CreateIssueLink

def create_issue_link(db:Session,issue_link:CreateIssueLink):
    link=IssueLink(**issue_link.model_dump())
    db.add(link)
    db.commit()
    db.refresh(link)
    return link

def get_all_issue_links(db:Session):
    return db.query(IssueLink).all()

def check_alreay_exists(db:Session, input_id, output_id):
    return db.query(IssueLink).filter(IssueLink.input_id==input_id, IssueLink.output_id==output_id).first()

def get_issue_link(db:Session,issue_link_id:int):
    return db.query(IssueLink).filter(IssueLink.id==issue_link_id).first()

