import logging

from fastapi import Depends
from app.core.get_db import get_database
from app.core.exceptions import (
    PermissionDeniedError,
    MasterNotFoundError,
    DatabaseError
)
from app.models.masters import Master
from app.models.service import Services
from app.repositories.auth import hash_pass
from sqlalchemy.orm import Session
from app.core.log import configure_logging
from app.schemas.admin import Create_Admin
from app.schemas.services import Create_Update_Service
configure_logging()
class AdminFunctions:
    def __init__(self, session: Session = Depends(get_database)): # type: ignore
        logging.info("Инициализация репозитория AdminFunctions с сессией базы данных.")
        self.session = session
    def check_role(self, sub: int):
        try:
            user = self.session.query(Master).filter(Master.id == sub).first()
            logging.info(f"Пользователь с ID {sub} найден для проверки роли.")
            if user is None:
                raise MasterNotFoundError()
            return user.role
        except MasterNotFoundError:
            logging.warning(f"Пользователь с ID {sub} не найден при проверке роли.")
            raise
        except Exception as e:
            logging.critical(f"Ошибка при проверке роли пользователя с ID {sub}: {e}")
            raise DatabaseError()
    def create_master(self, payload: Create_Admin, sub: int):
        try:
            role = self.check_role(sub)
            if role != 1:
                raise PermissionDeniedError()
            
            hash_password = hash_pass(payload.password)
            new_master = Master(
                name=payload.name, 
                surname=payload.surname, 
                hash_password=hash_password, 
                role=payload.role
            )
            self.session.add(new_master)
            self.session.commit()
            self.session.refresh(new_master)
            return {"message": "master created"}
        except (MasterNotFoundError, PermissionDeniedError):
            logging.warning(f"Ошибка при создании мастера: {MasterNotFoundError.__name__} или {PermissionDeniedError.__name__}")
            self.session.rollback()
            raise
        except Exception as e:
            logging.critical(f" ошибка при создании мастера: {e}")
            self.session.rollback()
            raise DatabaseError()
    def delete_master(self, master_id: int, sub: int):
        try:
            role = self.check_role(sub)
            if role != 1:
                raise PermissionDeniedError()

            master = self.session.query(Master).filter(Master.id == master_id).first()
            logging.info(f"Поиск мастера с ID {master_id} для удаления.")
            if not master:
                raise MasterNotFoundError()
            
            self.session.delete(master)
            self.session.commit()
            return {"message": "master deleted"}
        except MasterNotFoundError:
            logging.warning(f"Мастер с ID {master_id} не найден для удаления.")
            self.session.rollback()
            raise
        except Exception as e:
            logging.critical(f"ошибка при удалении мастера с ID {master_id}: {e}")
            self.session.rollback()
            raise DatabaseError()
    def add_new_service(self, sub: int, payload:Create_Update_Service):
        try:
            role = self.check_role(sub)
            if role != 1:
                raise PermissionDeniedError()
            new_service = Services(
                name = payload.name,
                priсe = payload.price,
                lead_time = payload.lead_time
            )
            self.session.add(new_service)
            self.session.commit()
            return {"message": "master deleted"}
        except MasterNotFoundError:
            logging.warning(f"Мастер с ID {master_id} не найден для удаления.")
            self.session.rollback()
            raise
        except Exception as e:
            logging.critical(f"ошибка при удалении мастера с ID {master_id}: {e}")
            self.session.rollback()
            raise DatabaseError()
