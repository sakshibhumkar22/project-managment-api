from src.models.organization import Organization
from sqlalchemy.orm import Session
from src.schema.organization import CreateOrganization


def create_organization(db: Session, org: CreateOrganization):
    organisation = Organization(**org.model_dump())
    db.add(organisation)
    db.commit()
    db.refresh(organisation)
    return organisation


# def base_query(db: Session):
#     return db.query(Organization).filter(Organization.is_deleted == "False")


def get_by_slug(db: Session, slug: str):
    return db.query(Organization).filter(Organization.slug == slug).first()


def get_org_by_id(db: Session, org_id):
    return db.query(Organization).filter(Organization.id == org_id).first()


def get_all_org(db: Session):
    return db.query(Organization).all()


def soft_delete(db: Session, org: Organization):
    org.is_deleted = True
    db.commit()
    return org
