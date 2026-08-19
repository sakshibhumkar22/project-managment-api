from sqlalchemy import Column, String, Integer, ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship


class OrganizationMember(Base):
    __tablename__="organization_member"

    id= Column(Integer, primary_key=True)
    user_id=Column(Integer, ForeignKey("users.id"))
    organization_id=Column(Integer, ForeignKey("organizations.id"))
    role= Column(String,nullable=False)

    users=relationship("User", back_populates="org_member")

    organizations=relationship("Organization", back_populates="org_member")


