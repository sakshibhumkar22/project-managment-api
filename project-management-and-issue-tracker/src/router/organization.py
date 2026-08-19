from fastapi import Depends, APIRouter, HTTPException
from src.db.session import get_db
from src.service.organization import (
    create_org_service,
    get_by_slug_service,
    get_org_id_service,
    soft_delete_service,
    get_all_org_service,
)
from sqlalchemy.orm import Session
from src.schema.organization import OrganizationResponse, CreateOrganization
from src.custom_exception.exceptions import (
    OrganizationAlreadyExists,
    OrganizationNotfound,
)
from typing import List
from src.utils.required_role import required_role

router = APIRouter(prefix="/organizations", tags=["organizations"])


@router.post("/", response_model=OrganizationResponse)
def create_organization(org: CreateOrganization, db: Session = Depends(get_db),user=Depends(required_role(['OWNER']))):
    try:
        return create_org_service(db, org)
    except OrganizationAlreadyExists:
        raise HTTPException(status_code=401, detail="Organization already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{slug}", response_model=OrganizationResponse)
def get_by_slug(slug: str, db: Session = Depends(get_db),user=Depends(required_role(['OWNER']))):
    try:
        return get_by_slug_service(db, slug)
    except OrganizationNotfound:
        raise HTTPException(status_code=401, detail="Organization not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{org_id}", response_model=OrganizationResponse)
def get_org_by_id(org_id: int, db: Session = Depends(get_db),user=Depends(required_role(['OWNER']))):
    try:
        return get_org_id_service(db, org_id)
    except OrganizationNotfound:
        raise HTTPException(status_code=404, detail="Organization does not exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=List[OrganizationResponse])
def get_all_org(db: Session = Depends(get_db),user=Depends(required_role(['OWNER','MEMBER']))):
    try:
        return get_all_org_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{org_id}")
def delete_org(org_id, db: Session = Depends(get_db),user=Depends(required_role(['OWNER']))):
    try:
        return soft_delete_service(db, org_id)
    except OrganizationNotfound:
        raise HTTPException(status_code=401, detail="Organization does not exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
