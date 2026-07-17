from app.core.session import Base
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import  relationship

class Photos(Base):
    __tablename__ = "photos"
    id = Column(Integer,primary_key=True,autoincrement=True)
    filename = Column(String, nullable=False)
    filepath = Column(String, nullable=False)
    purpose = Column(String, nullable=False) #avatar, portfolio

    