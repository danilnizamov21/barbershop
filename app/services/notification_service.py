from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import Depends

from app.core.get_db import get_database
from app.models.books import Books
class NotificationService:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session
    def generate_jwt(self)
    def get_books(self, date:datetime):
        start_of_day = date.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = date.replace(hour=23, minute=59, second=59, microsecond=999999)
        all_bookings_for_the_date = self.session.query(Books).filter(Books.date_time >= start_of_day, Books.date_time <= end_of_day, Books.status=="В ожидании")
        for booking in all_bookings_for_the_date:
