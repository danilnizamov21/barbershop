
from app.core.get_db import get_database
from app.core.exceptions import (
    ScheduleConflictError,
    ServiceNotFoundError,
    DatabaseError,
    MasterNotFoundError
)
from sqlalchemy.orm import Session
from fastapi import Depends

from app.models.schedules import Schedules
from app.models.masters_service import MastersServices 
from app.models.masters import Master
from app.models.service import Services
from app.schemas.master import AddMasterService, Create_Schedule, Update_Schedule

class MasterFunctions:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session

    def create_schedule(self, payload:Create_Schedule, master_id: int):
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
    
    def update_schedule(self, payload:Update_Schedule, master_id: int, weekday: str):
        try:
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
            self.session.rollback()
            raise
        except Exception as e:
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
            self.session.rollback()
            raise
        except Exception as e:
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
            raise
        except Exception as e:
            raise DatabaseError()
    
    def add_service_to_master(self, payload: AddMasterService, master_id: int):
        try:
            # Проверяем существование мастера
            master = self.session.query(Master).filter(Master.id == master_id).first()
            if not master:
                raise MasterNotFoundError()
            
            # Проверяем существование сервиса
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
            raise
        except Exception as e:
            self.session.rollback()
            raise DatabaseError()
