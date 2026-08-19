from sqlalchemy import Column, Integer, ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship


class IssueLabel(Base):
    __tablename__="issue_label"
    
    id= Column(Integer, primary_key=True)
    issue_id=Column(Integer, ForeignKey("issues.id"))
    label_id=Column(Integer, ForeignKey("labels.id"))

    issue=relationship("Issue", back_populates="issue_labels")

    label=relationship("Labels", back_populates="issue_labels")
