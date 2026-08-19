from sqlalchemy import Column, Integer, String, ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship

class Comment(Base):
    __tablename__="comments"

    id=Column(Integer, primary_key=True)
    content=Column(String, nullable=False)
    issue_id=Column(Integer, ForeignKey("issues.id"))
    user_id=Column(Integer, ForeignKey("users.id"))

    issue=relationship("Issue", back_populates="comments")

    user=relationship("User", back_populates="comments")
