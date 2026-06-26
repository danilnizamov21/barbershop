import asyncio
from datetime import datetime
import logging
from zoneinfo import ZoneInfo

from sqlalchemy.orm import Session
from fastapi import Depends
import jwt
from app.core.get_db import get_database
from app.core.log import configure_logging
from app.models.books import Books
from app.models.masters import Master
from app.models.service import Services
from notifications_app.email_ntfns import EmailSchema
from notifications_app.email_ntfns import confirmation_by_mail

import os
from dotenv import load_dotenv
load_dotenv()
secret = os.getenv("JWT_SECRET_KEY")
if secret is None:
    raise ValueError("JWT_SECRET_KEY не найден в .env файле!")
configure_logging()
class NotificationService:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session

    def generate_jwt(self,id: int) -> dict[str, str]:
        encoded_jwt_confirm = jwt.encode({"sub": f"{id}",
                                          "status": "Подтверждено"
                                          }, f"{secret}", algorithm="HS256")
        encoded_jwt_cancel= jwt.encode({"sub": f"{id}",
                                          "status": "Отменено"
                                          }, f"{secret}", algorithm="HS256")
        return {"confirm": encoded_jwt_confirm,
                "cancel": encoded_jwt_cancel}
    
        
    def send_booking_confirmations(self):
        try:
            date = datetime(2026, 6, 29)
            # date = datetime.now(ZoneInfo("Europe/Samara")) 
            start_of_day = date.replace(hour=0, minute=0, second=0, microsecond=0)
            end_of_day = date.replace(hour=23, minute=59, second=59, microsecond=999999)
            all_bookings_for_the_date = self.session.query(Books).filter(Books.date_time >= start_of_day, Books.date_time <= end_of_day, Books.status=="В ожидании").all()
            if not all_bookings_for_the_date :
                logging.info("записей нет")
            for booking in all_bookings_for_the_date:
                
                
                master_name=self.session.query(Master).filter(Master.id == booking.id_master).first()
                service_name=self.session.query(Services).filter(Services.id == booking.id_service).first()
                info = EmailSchema(
                    email=[booking.email], # type: ignore
                    date_time=booking.date_time,# type: ignore
                    user_name=booking.name,# type: ignore
                    master_name=master_name.name,# type: ignore
                    service_name=service_name.name# type: ignore
                )

                jwt_token =  self.generate_jwt(booking.id) # type: ignore
                asyncio.run(confirmation_by_mail(info, jwt_token["confirm"], jwt_token["cancel"]))
                logging.info(f"Подтверждение отправлено для бронирования #{booking.id} на {booking.email}")
        except Exception as e:
            logging.critical(f"ошибка при сборе данных для подтверждения по почте дата:{date} : {e}")# type: ignore
            


    def decode_jwt(self, token:str) -> dict[str, str]:
        decode_jwt = jwt.decode(token,f"{secret}",algorithms="HS256")
        return {
            "id": decode_jwt["sub"],
            "status": decode_jwt["status"]
        }
    
    def confirm_or_cancel_booking(self, id_booking:int, status:str):
        try:
            booking = self.session.query(Books).filter(Books.id == id_booking).first()
            booking.status = status # type: ignore
            self.session.commit()
            self.session.refresh(booking)
        except Exception as e:
            logging.critical(f"ошибка при изменении статуса бронирования id:{id_booking} на status:{status} : {e}")
            
        
