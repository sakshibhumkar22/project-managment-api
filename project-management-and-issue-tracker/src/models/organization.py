from sqlalchemy import Column, String, Integer, ForeignKey, Boolean
from src.db.base import Base
from sqlalchemy.orm import relationship

class Organization(Base):
    __tablename__="organizations"

    id= Column(Integer, primary_key=True)
    name= Column(String, nullable=False)
    slug=Column(String, nullable=False, unique=True)
    owned_by=Column(Integer,ForeignKey("users.id"))
    is_deleted=Column(Boolean,default=False)

    org_member=relationship("OrganizationMember", back_populates="organizations")

    workspace=relationship("WorkSpace", back_populates="organizations")