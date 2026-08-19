from sqlalchemy.orm import Session
from src.schema.issue_link import CreateIssueLink
from src.custom_exception.exceptions import IssueLinkAlreadyExists,IssueLinkNotFound
from src.repository.issue_link import create_issue_link, get_all_issue_links, check_alreay_exists,get_issue_link

def create_issue_link_service(db:Session,issue_link:CreateIssueLink):
    existing=check_alreay_exists(db,issue_link.input_id,issue_link.output_id)
    if existing:
        raise IssueLinkAlreadyExists(status_code=409, details="Issue link already exists")
    return create_issue_link(db,issue_link)

def get_all_issue_link_service(db:Session):
    return get_all_issue_links(db)

def get_issue_link_service(db:Session, issue_link_id):
    existing=get_issue_link(db,issue_link_id)
    if not existing:
        raise IssueLinkNotFound(status_code=404, details="Issue link not found")
    return existing

