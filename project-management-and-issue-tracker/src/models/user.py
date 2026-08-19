from sqlalchemy import Column, Integer, String,Boolean
from src.db.base import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="users"

    id= Column(Integer, primary_key=True, index=True)
    name=Column(String, nullable=False)
    email=Column(String, nullable=False, unique=True)
    password=Column(String, nullable=False)
    is_active=Column(Boolean, nullable=False, default=True)

    org_member=relationship("OrganizationMember", back_populates="users")

    proj_member=relationship("ProjectMember", back_populates="user")

    comments=relationship("Comment", back_populates="user")

    attachments=relationship("Attachment", back_populates="user")

    issue_historys=relationship("IssueHistory", back_populates="user")

