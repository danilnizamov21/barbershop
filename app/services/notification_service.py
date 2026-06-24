from datetime import datetime

from sqlalchemy.orm import Session
from fastapi import Depends
import jwt
from app.core.get_db import get_database
from app.models.books import Books
from app.models.masters import Master
from app.models.service import Services
from notifications_app.email_ntfns import EmailSchema
from notifications_app.email_ntfns import confirmation_by_mail


class NotificationService:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session
    def generate_jwt(self,id: int):
        encoded_jwt = jwt.encode({"sub": f"{id}"}, "secret", algorithm="HS256")
        return encoded_jwt
    
        
    def get_books(self, date:datetime):
        start_of_day = date.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = date.replace(hour=23, minute=59, second=59, microsecond=999999)
        all_bookings_for_the_date = self.session.query(Books).filter(Books.date_time >= start_of_day, Books.date_time <= end_of_day, Books.status=="В ожидании")
        for booking in all_bookings_for_the_date:
            
            user_email = booking.email
            booking_id = booking.id
            # master_name=self.session.query(Master).filter(Master.id == booking.id_master).first()
            # service_name=self.session.query(Services).filter(Services.id == booking.id_service00).first()
            # info = EmailSchema(
            #     email=booking.user_email,
            #     date_time=booking.date_time,
            #     user_name=booking.name,
            #     master_name=master_name.name,
            #     service_name=service_name.name
            # )

            jwt_token =  self.generate_jwt(booking_id)
            print (f"Почта юзера: {user_email}, JWT-токен: {jwt_token}")
            
    

    def decode_jwt(self, token:str):
        decode_jwt = jwt.decode(token,"secret",algorithms="HS256")
        return decode_jwt["sub"]