from datetime import datetime, timezone

from app.core.session import Base
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String


class Books(Base):
    __tablename__ = "books"
    id = Column(Integer, autoincrement=True, primary_key=True)
    id_master = Column(Integer, ForeignKey("masters.id"))
    id_service = Column(Integer, ForeignKey("services.id"))
    date_time = Column(DateTime, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))
    name = Column(String)
    surname = Column(String)
    number = Column(Integer)
    email = Column(String)
    status = Column(String,default="В ожидании")