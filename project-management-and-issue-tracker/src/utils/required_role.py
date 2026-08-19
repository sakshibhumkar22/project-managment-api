from fastapi import Depends, HTTPException
from src.models.organization_members import OrganizationMember
from src.models.project_member import ProjectMember
from sqlalchemy.orm import Session
from src.utils.dependency import get_current_user
from src.utils.enum import OrganizationMemberRole
from src.db.session import get_db
from src.models.user import User
from typing import List



def required_role(allowed_role: List[str]):
    def role_checker(org_id:int, db: Session=Depends(get_db),current_user: User = Depends(get_current_user)):
        member=db.query(OrganizationMember).filter(OrganizationMember.user_id==current_user.id,
                                                   OrganizationMember.organization_id==org_id).first()
        if not member:
            raise HTTPException(status_code=403, detail="Not a part of this organization")
        if member.role not in allowed_role:
            raise HTTPException(status_code=403, detail="Not permitted")
        return member

    return role_checker


def required_roles(allowed_role:List[str]):
    def role_checker(project_id:int, db: Session=Depends(get_db),current_user: User = Depends(get_current_user)):
        member=db.query(ProjectMember).filter(ProjectMember.user_id==current_user.id,ProjectMember.project_id==project_id).first()

        if not member:
            raise HTTPException(status_code=403, detail="Not a part of this organization")
        if member.role not in allowed_role:
            raise HTTPException(status_code=403, detail="Not permitted")
        return member
    return role_checker