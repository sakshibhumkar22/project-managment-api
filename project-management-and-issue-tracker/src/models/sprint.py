from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean
from src.db.base import Base
from sqlalchemy.orm import relationship



class Sprint(Base):
    __tablename__="sprint"

    id=Column(Integer, primary_key=True)
    name=Column(String, nullable=False)
    goal=Column(String, nullable=False)
    start_date=Column(DateTime)
    end_date=Column(DateTime)
    project_id=Column(Integer, ForeignKey("projects.id"))
    is_active=Column(Boolean,default=False)

    project=relationship("Project", back_populates="sprints")

    issues=relationship("Issue", back_populates="sprint")


