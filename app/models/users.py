from app.core.session import Base
from sqlalchemy import Column, ForeignKey, Integer, String,Time
from sqlalchemy.orm import  relationship

class Users(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True,autoincrement=True)
    name = Column(String,nullable=False)
    surname = Column(String,nullable=False)
    number = Column(String,nullable=False)

    user_comment = relationship("Comments", backref="users", cascade="all, delete-orphan")
    