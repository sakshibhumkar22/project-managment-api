from sqlalchemy.orm import Session
from src.models.organization import Organization
from src.repository.organization import create_organization, get_org_by_id, get_by_slug,soft_delete, get_all_org
from src.custom_exception.exceptions import OrganizationAlreadyExists,OrganizationNotfound
from src.schema.organization import CreateOrganization

def create_org_service(db:Session,org:CreateOrganization):
    slug_name=get_by_slug(db,org.slug)
    if slug_name:
        raise OrganizationAlreadyExists(status_code=401, details="Organization already exists")
    return create_organization(db,org)

def get_by_slug_service(db:Session,slug):
    slug_name=get_by_slug(db,slug)
    if not slug_name:
        raise OrganizationNotfound(status_code=404, details="Organization not found")
    return slug_name

def get_org_id_service(db:Session, org_id:int):
    existing=get_org_by_id(db,org_id)
    if not existing:
        raise OrganizationNotfound(status_code=404, details="Organization not found")
    return existing

def get_all_org_service(db:Session):
    return get_all_org(db)

def soft_delete_service(db:Session, org_id):
    org=get_org_by_id(db,org_id)
    if not org:
        raise OrganizationNotfound(status_code=404, details="Organization not found")
    soft_delete(db,org)
    return {"message": "Organization deleted"}


