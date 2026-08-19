from sqlalchemy import Column, Integer, String, ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship


class Board(Base):
    __tablename__="boards"
    id=Column(Integer, primary_key=True)
    name=Column(String, nullable=False)
    type=Column(String, nullable=False)
    project_id=Column(Integer, ForeignKey("projects.id"))

    projects=relationship("Project", back_populates="board")

    board_column=relationship("BoardColumn", back_populates="board")
