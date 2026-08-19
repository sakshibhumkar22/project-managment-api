from sqlalchemy import Column, String, Integer, ForeignKey, Boolean
from src.db.base import Base
from sqlalchemy.orm import relationship


class WorkSpace(Base):
    __tablename__="workspaces"

    id=Column(Integer, primary_key=True)
    name=Column(String, nullable=False)
    organization_id=Column(Integer, ForeignKey("organizations.id"))
    is_deleted=Column(Boolean, default=False)

    organizations=relationship("Organization", back_populates="workspace")


    projects=relationship("Project", back_populates="workspace")