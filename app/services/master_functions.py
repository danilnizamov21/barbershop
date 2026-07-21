
import logging

from app.core.get_db import get_database
from app.core.exceptions import (
    ScheduleConflictError,
    ServiceNotFoundError,
    DatabaseError,
    MasterNotFoundError
)
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException
from app.core.log import configure_logging
from app.models.schedules import Schedules
from app.models.masters_service import MastersServices 
from app.models.masters import Master
from app.models.service import Services
from app.models.books import Books
from app.schemas.master import AddMasterService, Create_Schedule, Update_Schedule, UpdateServiceMaster
configure_logging()
class MasterFunctions:
    def __init__(self, session: Session = Depends(get_database)):
        logging.info("Инициализация репозитория MasterFunctions с сессией")
        self.session = session

    def create_schedule(self, payload:Create_Schedule, master_id: int):
        try:
            new_schedule = Schedules(
                id_master=master_id,
                weekday=payload.weekday,
                start=payload.start_time,
                end=payload.end_time,
                start_of_lunch=payload.start_of_lunch,
                end_of_lunch=payload.end_of_lunch
            )
            self.session.add(new_schedule)
            self.session.commit()
            self.session.refresh(new_schedule)
            return new_schedule
        except Exception as e:
            logging.critical(f"Ошибка при создании расписания для мастера ID {master_id} на день {payload.weekday}: {e}")
            self.session.rollback()
            raise DatabaseError()
    
    def update_schedule(self, payload:Update_Schedule, master_id: int, weekday: str):
        try:
            logging.info(f"Попытка обновления расписания для мастера ID {master_id} на день {weekday}")
            schedule = self.session.query(Schedules).filter(
                Schedules.id_master == master_id, 
                Schedules.weekday == weekday
            ).first()
            
            if not schedule:
                raise ScheduleConflictError()
            
            schedule.start = payload.start_time# type: ignore
            schedule.end = payload.end_time# type: ignore
            schedule.start_of_lunch = payload.start_of_lunch# type: ignore
            schedule.end_of_lunch = payload.end_of_lunch# type: ignore

            self.session.commit()
            self.session.refresh(schedule)
            return schedule
        except ScheduleConflictError:
            logging.warning(f"Расписание для мастера ID {master_id} на день {weekday} не найдено при попытке обновления")
            self.session.rollback()
            raise
        except Exception as e:
            logging.critical(f"Ошибка при обновлении расписания для мастера ID {master_id} на день {weekday}: {e}")
            self.session.rollback()
            raise DatabaseError()
 
    def delete_day(self, weekday: str, master_id: int):
        try:
            schedule = self.session.query(Schedules).filter(
                Schedules.weekday == weekday, 
                Schedules.id_master == master_id
            ).first()
            
            if not schedule:
                raise ScheduleConflictError()
            
            self.session.delete(schedule)
            self.session.commit()
            return {"message": "day deleted"}
        except ScheduleConflictError:
            logging.warning(f"Расписание для мастера ID {master_id} на день {weekday} не найдено при попытке удаления")
            self.session.rollback()
            raise
        except Exception as e:
            logging.critical(f"Ошибка при удалении расписания для мастера ID {master_id} на день {weekday}: {e}")
            self.session.rollback()
            raise DatabaseError()
    def get_schedule(self, master_id: int):
        try:
            master = self.session.query(Master).filter(Master.id == master_id).first()
            if not master:
                raise MasterNotFoundError()
            
            schedule = self.session.query(Schedules).filter(Schedules.id_master == master_id).all()
            return schedule
        except MasterNotFoundError:
            logging.warning(f"Мастер с ID {master_id} не найден при попытке получения расписания")
            raise
        except Exception as e:
            logging.critical(f"Ошибка при получении расписания для мастера ID {master_id}: {e}")
            raise DatabaseError()
    
    def add_service_to_master(self, payload: AddMasterService, master_id: int):
        try:
            master = self.session.query(Master).filter(Master.id == master_id).first()
            if not master:
                raise MasterNotFoundError()

            service = self.session.query(Services).filter(Services.id == payload.id_service).first()
            if not service:
                raise ServiceNotFoundError()
            
            added_service = MastersServices(
                id_master=master_id,
                id_service=payload.id_service,
                added_value=payload.added_value,
                time=payload.time
            )
            self.session.add(added_service)
            self.session.commit()
            self.session.refresh(added_service)
            return added_service
        except (MasterNotFoundError, ServiceNotFoundError):
            self.session.rollback()
            logging.warning(f"Ошибка при добавлении услуги ID {payload.id_service} к мастеру ID {master_id}: мастер или услуга не найдены")
            raise
        except Exception as e:
            self.session.rollback()
            logging.critical(f"Ошибка при добавлении услуги к мастеру ID {master_id}: {e}")
            raise DatabaseError()
    def get_all_books(self, master_id: int):
        try:
            books = self.session.query(Books).filter(Books.id_master == master_id).all()
        except Exception as e:
            logging.warning(f"Ошибка при попытке получить все записи для мастера с ID {master_id} ошибка: {e}")
    def change_record_status(self, master_id: int, book_id:int, status:str):
        try:
            book = self.session.query(Books).filter(Books.id == book_id).first()
            if not book:
                logging.warning(f"запись с id {book_id} не найдена")
                raise ValueError("Запись не найдена")
            if book.id_master != master_id:# type: ignore
                logging.warning(f"мастер {master_id} не является владельцем записи {book_id}")
                raise PermissionError("у вас нет прав на изменение этой записи")
            old_status = book.status
            book.status = status# type: ignore

            self.session.commit()
            self.session.refresh(book)
            logging.info(f"Статус услуги изменен с {old_status} на {status}")
            return {"message": "статус изменен"}
        except Exception as e:
            
            self.session.rollback()
            logging.warning(f"Ошибка при изменее статуса услги - {book_id} : {e} ")
    def update_service(self,master_id: int, payload:  UpdateServiceMaster):
        try:
            service_for_update = self.session.query(MastersServices).filter(MastersServices.id_master == master_id, MastersServices.id_service == payload.id_service).first()
            if service_for_update is None:
                raise HTTPException(status_code=404, detail="услуга не найдена")
            service_for_update.added_value = payload.added_value# type: ignore
            service_for_update.time = payload.time# type: ignore
            self.session.commit()
            self.session.refresh(service_for_update)
            logging.info(f"услуга: {payload.id_service} обновлена")
            return{"message":"услуга обновлена"}
        except Exception as e:
            self.session.rollback()
            logging.warning(f"Ошибка при обновлении услуги-{payload.id_service} мастера-{master_id} ошибка - {e}")

    def change_status_for_service(self, master_id: int, id_service: int, new_status: int):
        try: 
            service_for_delete = self.session.query(MastersServices).filter(MastersServices.id_master == master_id, MastersServices.id_service == id_service).first()
            if not service_for_delete:
                raise HTTPException(status_code=404, detail="Услуга не найдена у данного мастера")
            
            service_for_delete.status = new_status# type: ignore
            self.session.commit()
            self.session.refresh(service_for_delete)

            logging.info(f"Мастер: {master_id} изменил статус услуги {id_service} на {new_status}")
            
            return{"message": "статус услуги изменен"}
        except Exception as e:
            logging.critical(f"Не получилось изменить статус услуги - Мастер:{master_id} Услуга:{id_service} Стаус{new_status} Ошибка:{e}")
            self.session.rollback()
            raise DatabaseError

            
    
    
