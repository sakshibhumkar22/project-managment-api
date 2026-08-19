from sqlalchemy import Column, Integer, String, ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship



class ProjectMember(Base):
    __tablename__="project_member"

    id= Column(Integer, primary_key=True)
    user_id=Column(Integer, ForeignKey("users.id"))
    project_id=Column(Integer, ForeignKey("projects.id"))
    role=Column(String, nullable=False)

    projects=relationship("Project", back_populates="proj_member")

    user=relationship("User", back_populates="proj_member")

    
