from sqlalchemy import Column, Integer, String, ForeignKey

from src.db.base import Base
from sqlalchemy.orm import relationship


class Labels(Base):
    __tablename__="labels"

    id=Column(Integer, primary_key=True)
    project_id=Column(Integer, ForeignKey("projects.id"))
    name=Column(String, nullable=False)
    color=Column(String, nullable=False)

    project=relationship("Project", back_populates="labels")

    issue_labels=relationship("IssueLabel", back_populates="label")


