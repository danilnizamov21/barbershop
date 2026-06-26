import logging
from typing import List, Optional
import uuid

from fastapi import Depends, HTTPException
from sqlalchemy import Column
from app.core.get_db import get_database
from app.core.exceptions import (
    PermissionDeniedError,
    MasterNotFoundError,
    DatabaseError,
    ServiceNotFoundError
)
import os
from pathlib import Path
from app.models.masters import Master
from app.models.photos import Photos
from app.models.service import Services
from app.services.auth import hash_pass
from sqlalchemy.orm import Session
from app.core.log import configure_logging
from app.schemas.admin import Create_Admin
from app.schemas.services import Create_Update_Service
configure_logging()

UPLOAD_FOLDER = "app/photos"
class AdminFunctions:
    def __init__(self, session: Session = Depends(get_database)): # type: ignore
        logging.info("Инициализация репозитория AdminFunctions с сессией базы данных.")
        self.session = session
    def check_role(self, sub: int) -> str:
        try:
            user = self.session.query(Master).filter(Master.id == sub).first()
            logging.info(f"Пользователь с ID {sub} найден для проверки роли.")
            if user is None:
                raise MasterNotFoundError()
            return user.role # type: ignore
        except MasterNotFoundError:
            logging.warning(f"Пользователь с ID {sub} не найден при проверке роли.")
            raise
        except Exception as e:
            logging.critical(f"Ошибка при проверке роли пользователя с ID {sub}: {e}")
            raise DatabaseError()
    def create_master(self, payload: Create_Admin, sub: int) -> dict[str,str]:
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
    def delete_master(self, master_id: int, sub: int) -> dict[str,str]:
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
    def add_new_service(self, sub: int, payload:Create_Update_Service) ->dict[str,str]:
        try:
            role = self.check_role(sub)
            if role != 1:
                raise PermissionDeniedError()
            new_service = Services(
                name = payload.name,
                price = payload.price,
                lead_time = payload.lead_time
            )
            self.session.add(new_service)
            self.session.commit()
            return {"message": f"service create {new_service}"}
        except Exception as e:
            logging.critical(f"ошибка при создании услуги с данными {payload.name, payload.price, payload.lead_time}: {e}")
            self.session.rollback()
            raise DatabaseError()
        
    def update_service(self, sub:int, service_id:int, payload:Create_Update_Service)->None:
        try:
            role = self.check_role(sub)
            if role != 1 :
                raise PermissionDeniedError
            service_for_update  = self.session.query(Services).filter(Services.id == service_id).first()
            if service_for_update is None or False:
                raise HTTPException(status_code=404, detail="услуга не найдена")
            
            service_for_update.name = payload.name# type: ignore
            service_for_update.price = payload.price,# type: ignore
            service_for_update.lead_time = payload.lead_time# type: ignore

            self.session.commit()
            self.session.refresh(service_for_update)
        except Exception as e:
            logging.critical(f"ошибка при обновлении услуги {service_id}: {e}")
            self.session.rollback()
            raise DatabaseError

                    
                
        
    def change_status_service(self, sub:int, service_id, status: int) -> None:
        try:
            role = self.check_role(sub)
            if role != 1:
                raise PermissionDeniedError
            service_for_delete = self.session.query(Services).filter(Services.id == service_id).first()
            if service_for_delete is None:
                raise ServiceNotFoundError
            service_for_delete.status = status# type: ignore
            self.session.commit()
            self.session.refresh(service_for_delete)
        except Exception as e:
            logging.critical(f"ошибка при изменении статуса услуги {service_id}: {e}")
            self.session.rollback()
            raise DatabaseError
        
    
    def save_photos(self, sub:int,file) -> Column[int] | None:
        try:
            role = self.check_role(sub)
            if role != 1:
                raise PermissionDeniedError

            Path(UPLOAD_FOLDER).mkdir(parents=True, exist_ok=True)
            ext = os.path.splitext(file.filename)[1]
            unique_name = f"{uuid.uuid4().hex}{ext}"
            filepath = os.path.join(UPLOAD_FOLDER, unique_name)
            
            with open(filepath, 'wb') as f:
                f.write(file.file.read())
            web_path = filepath.replace('\\', '/')
            photo = Photos(
                filename=unique_name,
                filepath=web_path
            )
            self.session.add(photo)
            self.session.commit()
            
            return photo.id
        except Exception as e:
            self.session.rollback()
            return None
    
    def get_all_photos(self) -> List[Photos] :
        try:
            photos = self.session.query(Photos).all()
            
            return photos
        except Exception as e:
            return []