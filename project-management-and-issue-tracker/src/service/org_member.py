from sqlalchemy.orm import Session
from src.models.organization_members import OrganizationMember
from src.repository.org_member import add_org_member, get_all_org_member,get_org_member,update_member
from src.custom_exception.exceptions import OrganizationMemberAlreadyExists,OrganizationMemberNotFound
from src.schema.organization_member import CreateOrgMember
from fastapi import HTTPException
from src.utils.enum import OrganizationMemberRole

def add_org_member_service(db:Session, user_id, org_id, role:OrganizationMemberRole):
    member=get_org_member(db, user_id,org_id)
    if member:
        raise OrganizationMemberAlreadyExists(status_code=409, details="Member already exists")
    return add_org_member(db,user_id,org_id,role)

def get_all_mem_service(db:Session):
    return get_all_org_member(db)

def get_org_member_service(db:Session, org_id):
    existing=get_org_member(db,org_id)
    if not existing:
        raise OrganizationMemberNotFound(status_code=404, details="Organization member not found")
    return existing

def update_org_mem_service(db:Session,org_id,data):
    org_member=get_org_member(db,org_id)
    if not org_member:
        raise OrganizationMemberNotFound(status_code=404, details="Organization member not found")
    return update_member(db,org_member,data)






