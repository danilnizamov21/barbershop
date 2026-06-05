
from app.core.session import Base
from sqlalchemy import Column, ForeignKey, Integer, String,Time

class Schedules(Base):
    __tablename__ = "schedules"
    id = Column(Integer, autoincrement=True, primary_key=True)
    id_master = Column(Integer, ForeignKey("masters.id"))
    weekday = Column(String)
    start =  Column(Time)
    end =Column(Time)
    start_of_lunch=Column(Time)
    end_of_lunch=Column(Time)
    
    