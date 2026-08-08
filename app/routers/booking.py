from fastapi import APIRouter, BackgroundTasks, Depends
from app.core.get_db import get_database
from app.models.books import Books
from app.services.booking_functions import BookingFunctions, SchedulesFunctions
from app.schemas.book import Create_Book
from sqlalchemy.orm import Session

from app.services.user_functions import UserFunctions
router = APIRouter()

@router.get("/get_all_services")
def get_all_services(bf:BookingFunctions=Depends()):
    services = bf.get_all_services()
    return services

@router.get("/get_all_masters")
def get_all_masters(bf:BookingFunctions=Depends()):
    masters = bf.get_all_masters()
    return masters

@router.get("/master_services/{id}")
def get_master_services(id:int, bf:BookingFunctions=Depends()):
    get_masters_services_table = bf.get_master_services(id)
    return get_masters_services_table

@router.get("/service/{id}")
def get_services_masters(id: int, bf:BookingFunctions=Depends()):
    masters_services = bf.get_service_masters(id)
    return masters_services

@router.get("schedule_master/{id}")
def get_schedule_master(id:int):
    return "Расписание мастера" #TODO: это точно надо заменить прописать функцию для выдачи расписания

@router.post("/book")
def book(payload: Create_Book,background_tasks: BackgroundTasks, bf:BookingFunctions=Depends()):
    new_booking = bf.create_booking(
        payload=payload,
        background_tasks=background_tasks
    )
    return {"message": "Бронирование успешно создано", "booking": new_booking}
    

@router.get("/get_free_slots")
def get_free_slots(id_master: int,date:str, id_service: int, weekday: str, sf: SchedulesFunctions = Depends()):
    return sf.get_free_slots(id_master, date, id_service, weekday)  

@router.get("/get_avatars")
def get_avatars(bf: UserFunctions = Depends()):
    return bf.get_avatars()

@router.get("/get_portfolio")
def get_portfolio(bf: UserFunctions = Depends()):
    return bf.get_porfolio()

@router.get("/get_avatar_master")
def get_master_avatar(master_id: int,bf: UserFunctions = Depends()):
    return bf.get_master_avatar(master_id=master_id)

