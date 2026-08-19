from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.models.issues import Issue
from src.models.project import Project
from src.schema.issues import CreateIssue, UpdateIssue
from src.utils.enum import IssueTypeEnum,PriorityLevel
from src.utils.enum import StatusEnum
from src.custom_exception.exceptions import ProjectNotFound, IssueNotFound
from src.service.borad_column import check_wip_limit
from src.repository.issue import (
    create_issue,
    get_all_issues,
    get_by_project_id,
    get_issue,
    next_sequence_number,
    update_issue,
    delete_issue,
    move_issue_to_column
)

status_flow = {
        StatusEnum.TO_DO: [StatusEnum.IN_PROGRESS],
        StatusEnum.IN_PROGRESS: [StatusEnum.CODE_REVIEW],
        StatusEnum.CODE_REVIEW: [StatusEnum.TESTING],
        StatusEnum.TESTING: [StatusEnum.DONE],
        StatusEnum.DONE: []
    }




def create_issue_service(db: Session, data: CreateIssue):

    sequence = next_sequence_number(db, data.project_id)
    issue_key = f"{"PROJ"}-{sequence}"

    issue = Issue(
        title=data.title,
        description=data.description,
        project_id=data.project_id,
        reporter_id=data.reporter_id,
        assignee_id=data.assignee_id,
        priority_levels=data.priority_levels,
        status=data.status,
        issue_type=data.issue_type,
        sequence_number=sequence,
        issue_key_id=issue_key,
        parent_id=data.parent_id,
        board_column_id=data.board_column_id,
        sprint_id=data.sprint_id,
        story_points=data.story_points,
        is_deleted=data.is_deleted,
    )
    return create_issue(db,issue)

def get_all_issues_service(db:Session):
    return get_all_issues(db)

def get_issue_service(db:Session, issue_id:int):
    existing=get_issue(db, issue_id)
    if not existing:
        raise IssueNotFound(status_code=404, details="Issue not found")
    return existing

def update_issue_service(db:Session, issue_id, data:UpdateIssue):
    issue=get_issue(db,issue_id)
    if not issue:
        raise IssueNotFound(status_code=404, details="Issue not found")
    current_status=StatusEnum(issue.status)
    new_status=data.status
    if new_status not in status_flow[current_status]:
        raise HTTPException(status_code=400, detail=f"Invalid status transition {current_status} : {new_status}")
    issue.status=new_status.value
    return update_issue(db,issue, data)

def delete_issue_service(db:Session,issue_id):
    issue=get_issue(db, issue_id)
    if not issue:
        raise IssueNotFound(status_code=404, details="Issue not found")
    delete_issue(db, issue)
    return {"message": "Issue deleted"}



def move_issues_service(db:Session, issue_id:int, column_id:int):
    issue=get_issue(db,issue_id)
    if not issue:        
        raise Exception("Issue not found")
    warning=check_wip_limit(db,column_id)

    update_issue=move_issue_to_column(db,issue,column_id)
    return{"issue": update_issue,"warning":warning}