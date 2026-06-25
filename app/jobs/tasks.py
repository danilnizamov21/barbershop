import logging
from app.core.session import SessionLocal
from app.services.notification_service import NotificationService

def send_daily_confirmations_task():  
    logging.info("Фоновая задача: старт проверки бронирований...")
    with SessionLocal() as session:
        service = NotificationService(session)
        service.send_booking_confirmations()
        
    logging.info("Фоновая задача: завершена.")