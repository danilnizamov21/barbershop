
import logging

from app.core.get_db import get_database
from app.core.exceptions import (
    ScheduleConflictError,
    ServiceNotFoundError,
    DatabaseError,
    MasterNotFoundError
)
from sqlalchemy.orm import Session
from fastapi import Depends
from app.core.log import configure_logging
from app.models.schedules import Schedules
from app.models.masters_service import MastersServices 
from app.models.masters import Master
from app.models.service import Services
from app.schemas.master import AddMasterService, Create_Schedule, Update_Schedule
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
            
            schedule.start = payload.start_time
            schedule.end = payload.end_time
            schedule.start_of_lunch = payload.start_of_lunch
            schedule.end_of_lunch = payload.end_of_lunch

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
