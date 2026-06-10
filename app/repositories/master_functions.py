
from app.core.get_db import get_database
from sqlalchemy.orm import Session
from fastapi import Depends

from app.models.schedules import Schedules
from app.schemas.schedule import Create_Schedule, Update_Schedule

class MasterFunctions:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session

    def create_schedule(self, payload:Create_Schedule):
        new_schedule = Schedules(
            id_master=payload.id_master,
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
    
    def update_schedule(self, payload:Update_Schedule, master_id: int):
        schedule = self.session.query(Schedules).filter(Schedules.id == master_id).first()
        if not schedule:
            return {"error": "Schedule not found"}
        
        schedule.id_master = payload.id_master
        schedule.weekday = payload.weekday
        schedule.start = payload.start_time
        schedule.end = payload.end_time
        schedule.start_of_lunch = payload.start_of_lunch
        schedule.end_of_lunch = payload.end_of_lunch
        
        self.session.commit()
        self.session.refresh(schedule)
        return schedule
    
    def delete_day(self,weekday: str, master_id: int):
        schedule = self.session.query(Schedules).filter(Schedules.weekday == weekday, Schedules.id_master == master_id).first()
        if not schedule:
            return {"error": " not found"}
        
        self.session.delete(schedule)
        self.session.commit()
        return {"message": "day deleted"}