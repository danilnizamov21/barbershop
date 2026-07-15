from app.core.session import Base
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import  relationship

class Master(Base):
    __tablename__ = "masters"
    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    hash_password = Column(String, nullable=False)
    role = Column(Integer, default=0) # 0 парикмахер, 1 админ
    status = Column(Integer, default=1) #статус активности парикмахера
    avatar = Column(Integer, ForeignKey('photos.id'), nullable=True)
    
    master_service = relationship("MastersServices", backref="masters", cascade="all, delete-orphan")
    schedules = relationship("Schedules", backref="masters", cascade="all, delete-orphan")