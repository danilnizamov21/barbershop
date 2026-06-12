import logging

from app.core.log import configure_logging
from app.core.session import SessionLocal

configure_logging()
def get_database():
    db = SessionLocal()
    try:
        yield db
        logging.info("Сессия базы данных создана и успешно передана")
    except Exception as e:
        
        print(f"Database error: {e}")
        logging.critical(f"Ошибка базы данных: {e}")  
        raise
    finally:
        db.close()