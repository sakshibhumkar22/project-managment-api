from sqlalchemy import Column, Integer, String,ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship


class IssueHistory(Base):
    __tablename__="issue_history"

    id=Column(Integer, primary_key=True)
    field_name=Column(String, nullable=False)
    issue_id=Column(Integer, ForeignKey("issues.id"))
    old_value=Column(String)
    new_value=Column(String)
    changed_by=Column(Integer, ForeignKey("users.id"))
    

    issue=relationship("Issue", back_populates="issue_historys")

    user=relationship("User", back_populates="issue_historys")