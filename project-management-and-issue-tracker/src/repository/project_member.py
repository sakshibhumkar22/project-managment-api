from sqlalchemy.orm import Session
from src.schema.project_member import CreateProjectMember
from src.models.project_member import ProjectMember
from src.utils.enum import ProjectMemberRole

def create_project_member(db:Session, user_id:int, proj_id:int, role:ProjectMemberRole):
    project_member=ProjectMember(user_id=user_id,project_id=proj_id, role=role)
    db.add(project_member)
    db.commit()
    db.refresh(project_member)
    return project_member

def get_all_member(db:Session):
    return db.query(ProjectMember).all()

def get_member_by_id(db:Session,user_id:int, proj_id:int):
    return db.query(ProjectMember).filter( ProjectMember.user_id==user_id,ProjectMember.id==proj_id).first()

def update_proj_member(db:Session, member,data):
    for key, value in data.model_dump(exclude_unset=True).items():
         setattr(member, key, value)
    db.commit()
    db.refresh(member)
    return member
