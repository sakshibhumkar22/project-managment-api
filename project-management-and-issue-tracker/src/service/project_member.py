from sqlalchemy.orm import Session
from src.custom_exception.exceptions import ProjectMemberAlreadyExists, ProjectMemberNotFound
from src.utils.enum import ProjectMemberRole
from src.repository.project_member import create_project_member, get_all_member,get_member_by_id,update_proj_member


def assign_project_member_service(db:Session,user_id:int, proj_id:int, role:ProjectMemberRole):
    existing=get_member_by_id(db,user_id,proj_id)
    if existing:
        raise ProjectMemberAlreadyExists(status_code=409, details="Project member already exists")
    return create_project_member(db,user_id,proj_id,role)

def get_all_member_service(db:Session):
    return get_all_member(db)

def get_member_by_id_service(db:Session, user_id:int, proj_id:int):
    existing=get_member_by_id(db,user_id,proj_id)
    if not existing:
        raise ProjectMemberNotFound(status_code=404, details="Project Member not found")
    return existing

def update_member_service(db:Session, user_id,proj_id,data):
    proj_member=get_member_by_id(db, user_id,proj_id)
    if not proj_member:
        raise ProjectMemberNotFound(status_code=404, details="Project Member not found")
    return update_proj_member(db,proj_member,data)

