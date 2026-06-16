from app.core.session import Base
from sqlalchemy import Column, Integer, String,Time

class Services(Base):
    __tablename__ = "services"
    id = Column(Integer,autoincrement=True, primary_key=True)
    name = Column(String)
    price = Column(Integer,nullable=False)
    lead_time = Column(Integer)
    status = Column(Integer, nullable=False, default=1)