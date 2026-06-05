from fastapi import APIRouter, Depends
from app.core.get_db import get_database
from app.models.books import Books
from app.repositories.booking_functions import BookingFunctions, SchedulesFunctions
from app.repositories.master_functions import MasterFunctions
from app.schemas.book import Create_Book
from sqlalchemy.orm import Session

from app.schemas.schedule import Create_Schedule, Update_Schedule

router = APIRouter()

#создать расписание (ручка для мастера)
@router.post("/create_schedule")
def create_schedule(payload: Create_Schedule, sd: MasterFunctions = Depends()):
    return sd.create_schedule(payload)

@router.put("/update_schedule")
def update_schedule(payload: Update_Schedule, sd: MasterFunctions = Depends()):
    return sd.update_schedule(payload)

