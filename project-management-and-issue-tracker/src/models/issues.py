from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from src.db.base import Base
from sqlalchemy.orm import relationship


class Issue(Base):
    __tablename__ = "issues"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    reporter_id = Column(Integer, ForeignKey("users.id"))
    assignee_id = Column(Integer, ForeignKey("users.id"))
    issue_type = Column(String)  # epic, story, subtask...
    priority_levels = Column(String)  # critical, high, medium, low
    status=Column(String, nullable=False, server_default="TO_DO")
    sequence_number = Column(Integer)
    issue_key_id = Column(String, nullable=False)
    parent_id = Column(Integer, ForeignKey("issues.id"))
    board_column_id = Column(Integer, ForeignKey("borad_column.id"))
    sprint_id = Column(Integer, ForeignKey("sprint.id"), nullable=True)
    story_points = Column(Integer)
    is_deleted = Column(Boolean, default=False)

    reporter = relationship("User", foreign_keys=[reporter_id])
    assignee = relationship("User", foreign_keys=[assignee_id])

    parent = relationship("Issue", remote_side=[id])
    project = relationship("Project", back_populates="issues")

    board_column = relationship("BoardColumn", back_populates="issues")

    sprint = relationship("Sprint", back_populates="issues")

    comments = relationship("Comment", back_populates="issue")

    issue_labels = relationship("IssueLabel", back_populates="issue")

    attachmnets = relationship("Attachment", back_populates="issue")

    issue_historys = relationship("IssueHistory", back_populates="issue")

    input_link=relationship("IssueLink", foreign_keys="IssueLink.input_id", back_populates="issues_input")
    output_link=relationship("IssueLink", foreign_keys="IssueLink.output_id", back_populates="issues_output")
