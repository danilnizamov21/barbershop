
from app.core.get_db import get_database
from sqlalchemy.orm import Session
from fastapi import Depends

from app.models.schedules import Schedules
from app.schemas.schedule import Create_Schedule

class MasterFunctions:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session

    def create_schedule(self, payload:Create_Schedule):
        new_schedule = Schedules(
            id_master=payload.id_master,
            weekday=payload.weekday,
            start=payload.start_time,
            end=payload.end_time
        )
        self.session.add(new_schedule)
        self.session.commit()
        self.session.refresh(new_schedule)
        return new_schedule