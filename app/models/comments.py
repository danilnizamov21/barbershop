from app.core.session import Base
from sqlalchemy import Column, Date, ForeignKey, Integer,Text


class Comments(Base):
    __tablename__ = "comments"
    id = Column(Integer, primary_key=True,autoincrement=True)
    user_id = Column(Integer,ForeignKey("users.id", ondelete="CASCADE"))
    content = Column(Text, nullable=False)
    timestamp = Column(Date)
    