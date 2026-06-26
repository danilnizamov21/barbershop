import logging

from authx import AuthX, AuthXConfig
from fastapi.params import Depends
from passlib.hash import bcrypt_sha256
from sqlalchemy.orm import Session
from app.core.exceptions import AuthenticationError, DatabaseError, DatabaseError, UserAlreadyExistsError
from app.core.get_db import get_database
from app.core.log import configure_logging
from app.models.masters import Master
from app.schemas.admin import Login
import os
from dotenv import load_dotenv
load_dotenv()
secret = os.getenv("JWT_SECRET_KEY")
config = AuthXConfig(
    JWT_SECRET_KEY=secret,
    JWT_ACCESS_COOKIE_NAME="access_token",
    JWT_TOKEN_LOCATION=["cookies"],
    JWT_ACCESS_TOKEN_EXPIRES=3600, #type: ignore
    JWT_COOKIE_CSRF_PROTECT=False,
    JWT_ALGORITHM="HS256"
)
auth = AuthX(config=config)
configure_logging()
def hash_pass(password):
    try:
        hash = bcrypt_sha256.hash(password)
        return hash
    except Exception as e:
        logging.critical(f"Ошибка при хешировании пароля: {e}")
        raise DatabaseError()

def verify_password(password, hashed_password):
    try:
        return bcrypt_sha256.verify(password,hashed_password)
    except Exception as e:
        logging.critical(f"Ошибка при проверке пароля: {e}")
        raise DatabaseError()

class Auth:
    def __init__(self, session: Session = Depends(get_database)): # type: ignore
        logging.info("инициализация репозитория Auth с сессией ")
        self.session = session

    def login(self, payload:Login):
        try:
            user = self.session.query(Master).filter(
                Master.name == payload.firstname, 
                Master.surname == payload.surname
            ).first()
            
            if user and verify_password(payload.password, user.hash_password):
                return auth.create_access_token(uid=str(user.id))
            else:
                raise AuthenticationError() 
                
        except AuthenticationError:
           
            logging.warning(f"Неудачная попытка входа: {payload.firstname} {payload.surname}")
            raise  
            
        except Exception as e:
            logging.critical(f"Ошибка БД при входе {payload.firstname} {payload.surname}: {e}")
            raise DatabaseError()
    
    

