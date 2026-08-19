from sqlalchemy import Column, Integer, String, ForeignKey
from src.db.base import Base
from sqlalchemy.orm import relationship

class BoardColumn(Base):
    __tablename__="borad_column"

    id= Column(Integer, primary_key=True)
    workflow= Column(String, nullable=False)  #to-do, in progress
    wip_limit=Column(Integer, nullable=True)
    board_id=Column(Integer, ForeignKey("boards.id"))

    board=relationship("Board", back_populates="board_column")

    issues=relationship("Issue", back_populates="board_column")



