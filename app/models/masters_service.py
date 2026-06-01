from app.core.session import Base
from sqlalchemy import Column, ForeignKey, Integer, String,Time


class MastersServices(Base):
    __tablename__ = "masters_services"
    id = Column(Integer,primary_key=True,autoincrement=True)
    id_master = Column(Integer,ForeignKey("masters.id"))
    id_service = Column(Integer,ForeignKey("services.id"))
    added_value = Column(Integer,default=0)
    time = Column(Integer,default=0)
    
    