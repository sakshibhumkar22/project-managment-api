from sqlalchemy import Column, Integer, String, ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship

class IssueLink(Base):
    __tablename__="issue_links"

    id=Column(Integer, primary_key=True)
    input_id=Column(Integer, ForeignKey("issues.id"))
    output_id=Column(Integer,ForeignKey("issues.id"))
    link_type=Column(String, nullable=False)

    issues_input=relationship("Issue", foreign_keys=[input_id], back_populates="input_link")
    issues_output=relationship("Issue",foreign_keys=[output_id], back_populates="output_link")
