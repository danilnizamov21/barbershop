from app.core.session import Base
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import  relationship

class Master(Base):
    __tablename__ = "masters"
    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    schedule = Column(Integer)

    master_service = relationship("MastersServices", backref="masters", cascade="all, delete-orphan")
    schedules = relationship("Schedules", backref="masters", cascade="all, delete-orphan")