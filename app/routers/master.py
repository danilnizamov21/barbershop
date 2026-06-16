from fastapi import APIRouter, Depends
from app.core.get_db import get_database
from app.models.books import Books
from app.repositories.booking_functions import BookingFunctions, SchedulesFunctions
from app.repositories.master_functions import MasterFunctions
from app.schemas.book import Create_Book
from sqlalchemy.orm import Session
from app.repositories.auth import auth
from app.schemas.master import AddMasterService, Create_Schedule, Update_Schedule, UpdateServiceMaster

router = APIRouter()

#работа с расписанием
@router.post("/create_schedule", dependencies=[Depends(auth.access_token_required)])
def create_schedule(payload: Create_Schedule, sd: MasterFunctions = Depends(), user_data=Depends(auth.access_token_required)):
    user_id = int(user_data.sub)
    return sd.create_schedule(payload, master_id=user_id)

@router.put("/update_schedule", dependencies=[Depends(auth.access_token_required)])
def update_schedule(weekday: str, payload: Update_Schedule, sd: MasterFunctions = Depends(), user_data=Depends(auth.access_token_required)):
    user_id = int(user_data.sub)
    return sd.update_schedule(payload, user_id,weekday)

@router.delete("/delete_schedule", dependencies=[Depends(auth.access_token_required)])
def delete_schedule(weekday: str, sd: MasterFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    user_id = int(user_data.sub)
    return sd.delete_day(weekday, user_id)
@router.get("/get_schedule", dependencies=[Depends(auth.access_token_required)])
def get_schedule(sd: MasterFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    user_id = int(user_data.sub)
    return sd.get_schedule(user_id)


#работа с записями
@router.post("/change_book_status", dependencies=[Depends(auth.access_token_required)])
def change_book_status(book_id: int, status: str,mf: MasterFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    user_id = int(user_data.sub)
    return mf.change_record_status(user_id, book_id, status)


#работа с услгами
@router.post("/add_service", dependencies=[Depends(auth.access_token_required)])
def add_service_to_master(payload: AddMasterService, mf: MasterFunctions = Depends(), user_data=Depends(auth.access_token_required)):
    user_id = int(user_data.sub)
    return mf.add_service_to_master(payload, user_id)
@router.put("/update_service",dependencies=[Depends(auth.access_token_required)])
def update_service(payload:UpdateServiceMaster,mf: MasterFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    user_id = int(user_data.sub)
    return mf.update_service(user_id, payload)
@router.post("/change_status_for_service",dependencies=[Depends(auth.access_token_required)])
def change_status_for_service(id_service: int, mf:MasterFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    user_id = int(user_data.sub)
    status = 0
    return mf.change_status_for_service(user_id,id_service, status)