from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from sqlalchemy.orm import Session
from src.service.org_member import add_org_member_service, get_all_mem_service,get_org_member_service,update_org_mem_service
from src.custom_exception.exceptions import OrganizationMemberNotFound
from src.schema.organization_member import CreateOrgMember,OrgMemberResponse, UpdateOrgMember
from src.utils.required_role import required_role
from src.utils.enum import OrganizationMemberRole
from typing import List

router=APIRouter(prefix="/org_members", tags=["org_members"])

@router.post("/", response_model=OrgMemberResponse)
def add_member(user_id,org_id,role:OrganizationMemberRole, db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return add_org_member_service(db,user_id,org_id,role)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/", response_model=List[OrgMemberResponse])
def get_all_org_member( db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return get_all_mem_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/{org_id}", response_model=OrgMemberResponse)
def get_org_member(org_id, db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return get_org_member_service(db, org_id)
    except OrganizationMemberNotFound:
        raise HTTPException (status_code=404, detail="Organization member not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.patch("/{org_id}", response_model=OrgMemberResponse)
def update_org_member(org_id,data:UpdateOrgMember, db:Session=Depends(get_db),user=Depends(required_role(['OWNER','ADMIN']))):
    try:
        return update_org_mem_service(db,org_id,data)
    except OrganizationMemberNotFound:
        raise HTTPException (status_code=404, detail="Organization member not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    