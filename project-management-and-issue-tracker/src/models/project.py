from sqlalchemy import Column, String, Integer, ForeignKey, Boolean
from src.db.base import Base
from sqlalchemy.orm import relationship


class Project(Base):
    __tablename__="projects"

    id=Column(Integer, primary_key=True)
    name=Column(String, nullable=False, unique=True)
    key=Column(String, nullable=False)
    workspace_id=Column(Integer, ForeignKey("workspaces.id"))
    type=Column(String, nullable=False)
    visiblity=Column(String, nullable=False)
    is_archive=Column(Boolean, default=False)
    is_deleted=Column(Boolean, default=False)


    workspace=relationship("WorkSpace", back_populates="projects")

    proj_member=relationship("ProjectMember", back_populates="projects")

    board=relationship("Board", back_populates="projects")

    sprints=relationship("Sprint", back_populates="project")

    issues=relationship("Issue", back_populates="project")

    labels=relationship("Labels", back_populates="project")

