from sqlalchemy import Column, Integer, String, ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship


class Attachment(Base):
    __tablename__="attachemnts"

    id=Column(Integer, primary_key=True)
    file_url=Column(String, nullable=False)
    file_type=Column(String)
    file_size=Column(Integer)
    issue_id=Column(Integer, ForeignKey("issues.id"))
    uploaded_user= Column(Integer, ForeignKey("users.id"))

    issue=relationship("Issue", back_populates="attachmnets")

    user=relationship("User", back_populates="attachments")


