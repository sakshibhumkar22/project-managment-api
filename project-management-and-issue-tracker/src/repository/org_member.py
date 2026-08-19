from src.models.organization_members import OrganizationMember
from sqlalchemy.orm import Session
from src.schema.organization_member import CreateOrgMember
from src.utils.enum import OrganizationMemberRole

def add_org_member(db: Session, user_id, org_id, role:OrganizationMember):
    org_member = OrganizationMember(user_id=user_id, organization_id=org_id, role=role)
    db.add(org_member)
    db.commit()
    db.refresh(org_member)
    return org_member


def get_all_org_member(db: Session):
    return db.query(OrganizationMember).all()


def get_org_member(db: Session, org_id: int):
    return db.query(OrganizationMember).filter( OrganizationMember.organization_id==org_id).first()


def update_member(db: Session, member, data):
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(member, key, value)
    db.commit()
    db.refresh(member)
    return member
