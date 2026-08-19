from sqlalchemy.orm import Session
from src.models.issues import Issue
from src.models.project import Project
from sqlalchemy import func
from src.utils.enum import IssueTypeEnum, PriorityLevel
from src.schema.issues import CreateIssue


def create_issue(db: Session, data: CreateIssue):
    issues = Issue(
        title=data.title,
        description=data.description,
        project_id=data.project_id,
        reporter_id=data.reporter_id,
        assignee_id=data.assignee_id,
        priority_levels=data.priority_levels,
        issue_type=data.issue_type,
        status=data.status,
        sequence_number=data.sequence_number,
        issue_key_id=data.issue_key_id,
        parent_id=data.parent_id,
        board_column_id=data.board_column_id,
        sprint_id=data.sprint_id,
        story_points=data.story_points,
        is_deleted=data.is_deleted,
    )
    db.add(issues)
    db.commit()
    db.refresh(issues)
    return issues


def get_all_issues(db: Session):
    return db.query(Issue).all()


def get_issue(db: Session, issue_id: int):
    return db.query(Issue).filter(Issue.id == issue_id).first()


def next_sequence_number(db: Session, project_id: int):
    sequence_max = db.query(
        func.max(Issue.sequence_number).filter(Issue.project_id == project_id)
    ).scalar()
    return 101 if not sequence_max else sequence_max + 1


def get_by_project_id(db: Session, project_id):
    return db.query(Project).filter(Project.id == project_id).first()

def update_issue(db:Session, issue,data):
    for key,value in data.model_dump(exclude_unset=True).items():
        setattr(issue,key,value)
        db.commit()
        db.refresh(issue)
        return issue

def delete_issue(db: Session, issue: Issue):
    issue.is_deleted = True
    db.commit()
    return issue

def move_issue_to_column(db:Session, issue:Issue, column_id: int):    
    issue.board_column_id = column_id    
    db.commit()    
    db.refresh(issue)    
    return issue
