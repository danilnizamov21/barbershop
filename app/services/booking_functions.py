import asyncio
from datetime import date, datetime, timedelta, timezone
import logging

from fastapi import BackgroundTasks, Depends
from sqlalchemy.orm import Session
from app.core.exceptions import (
    MasterNotFoundError, 
    ServiceNotFoundError,
    SlotNotAvailableError,
    InvalidBookingError,
    DatabaseError
)
from app.core.get_db import get_database
from app.core.log import configure_logging
from app.models.books import Books
from app.models.masters import Master
from app.models.masters_service import MastersServices
from app.models.schedules import Schedules
from app.models.service import Services
from app.models.users import Users
from app.schemas.book import Create_Book
from app.schemas.services import MastersWithService, ServicesFromMaster
from app.schemas.master import MasterResponse
from notifications_app.email_ntfns import EmailSchema, email_send
UTC_PLUS_4 = timezone(timedelta(hours=0))
ACTIVE_STATUSES = ["В ожидании", "Подтверждено", "Выполнено"]
def normalize_to_utc4(value):
    if isinstance(value, str):
        value = datetime.strptime(value, "%Y-%m-%d %H:%M")
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC_PLUS_4)
    return value.astimezone(UTC_PLUS_4)

configure_logging()
class BookingFunctions:
    def __init__(self, session: Session = Depends(get_database)):
        logging.info("инициализация репозитория BookingFunctions с сессией ")
        self.session = session

    def get_all_masters(self):
        try:
            all_masters = self.session.query(Master).filter(Master.status == 1).all()
            
            if not all_masters :
                return {"message":"мастера отсутсвуют"}
            return [MasterResponse.model_validate(master) for master in all_masters]
        except Exception as e:
            logging.critical(f"Ошибка при получении всех мастеров: {e}")
            raise DatabaseError()

    def get_all_services(self):
        try:
            all_services = self.session.query(Services).filter(Services.status == 1).all()
            if not all_services:
                return {"message": "услуги отсутсвуют"}
            return all_services
        except Exception as e:
            logging.critical(f"Ошибка при получении всех услуг: {e}")
            raise DatabaseError()

    def get_master_services(self, id: int):
        try:
            get_masters_services_table = self.session.query(MastersServices).filter(MastersServices.id_master==id, MastersServices.status == 1).all() #переменная для получения промежуточной таблицы так кака в ней храним id причвески и id парикмахера
            result = []
            for ms in get_masters_services_table:
                service = self.session.query(Services).filter(Services.id == ms.id_service).first()
                if service:
                    result.append(ServicesFromMaster(
                        name=service.name, # type: ignore
                        price=ms.added_value+service.price, # type: ignore
                        time=ms.time + service.lead_time # type: ignore
                    ))
            return result
        except Exception as e:
            logging.critical(f"Ошибка при получении услуг мастера с ID {id}: {e}")
            raise ServiceNotFoundError()

    def get_service_masters(self, id: int):
        masters_services = self.session.query(MastersServices).filter(MastersServices.id_service==id, MastersServices.status == 1).all()
        try:
            service = self.session.query(Services).filter(Services.id==id).first()
            result = []
            for ms in masters_services:
                master = self.session.query(Master).filter(Master.id == ms.id_master, Master.status == 1).first()
                if master: 
                    result.append(MastersWithService(
                        name=master.name, # type: ignore
                        surname=master.surname, # pyright: ignore[reportArgumentType]
                        price=ms.added_value+service.price, # type: ignore
                        lead_time=ms.time + service.lead_time # type: ignore
                    ))
            return result
        except Exception as e:
            logging.critical(f"Ошибка при получении мастеров для услуги с ID {id}: {e}")
            raise MasterNotFoundError()
    def user_crete(self, name_user:str, surname_user:str, number_user:str) -> None:
        try:
            user = self.session.query(Users).filter(Users.number == number_user).first()
            if not user or user is None:
                create_user = Users(
                        name = name_user,
                        surname = surname_user,
                        number = number_user
                )
                self.session.add(create_user)
                self.session.commit()
                self.session.refresh(create_user)
        except Exception as e:
            logging.critical(f"ошибка в создании пользователя name:{name_user}, surname{surname_user}, number{number_user}: {e}")

    def create_booking(self, payload: Create_Book,background_tasks: BackgroundTasks):
        try:
           
            master = self.session.query(Master).filter(Master.id == payload.id_master).first()
            if not master:
                raise MasterNotFoundError()
            
            
            service = self.session.query(Services).filter(Services.id == payload.id_service).first()
            if not service:
                raise ServiceNotFoundError()
            
            
            booking_time_aware = normalize_to_utc4(payload.date_time)
            if booking_time_aware < datetime.now(UTC_PLUS_4):
                raise InvalidBookingError("Нельзя забронировать на прошедшее время")

            booking_time = booking_time_aware.replace(tzinfo=None)
            payload.date_time = booking_time
            
            existing = self.session.query(Books).filter(
                Books.id_master == payload.id_master,
                Books.date_time == payload.date_time
            ).first()
            
            if existing:
                raise SlotNotAvailableError()
            
            obj_a = SchedulesFunctions(self.session)
            date_obj = booking_time if isinstance(booking_time, datetime) else datetime.strptime(str(booking_time), "%Y-%m-%d")
            day_number = date_obj.weekday()
            days_ru = ['понедельник', 'вторник', 'среда', 'четверг', 'пятница', 'суббота', 'воскресенье']
            res = obj_a.get_free_slots(payload.id_master, payload.date_time, payload.id_service, days_ru[day_number])
            
            # мщем доступный слот
            slot_found = False
            for slot in res:
                if slot["start"] <= booking_time < slot["end"]:
                    slot_found = True
                    break
            
            if not slot_found:
                raise SlotNotAvailableError()
            
            new_booking = Books(
                id_master=payload.id_master,
                id_service=payload.id_service,
                date_time=payload.date_time,
                name=payload.name,
                surname=payload.surname,
                number=payload.number,
                email=payload.email,
                status="В ожидании"
            )
            self.user_crete(payload.name, payload.surname, payload.number)
            self.session.add(new_booking)
            self.session.commit()
            self.session.refresh(new_booking)

            master_name_surnamee = self.session.query(Master).filter(Master.id == payload.id_master).first()
            service_name = self.session.query(Services).filter(Services.id == payload.id_service).first()

            email_data = EmailSchema(email=[payload.email],
                                     date_time=payload.date_time,
                                     user_name=payload.name,
                                     master_name=f"{master_name_surnamee.name} {master_name_surnamee.surname}",# type: ignore
                                     service_name=service_name.name,# type: ignore
                                     )
            background_tasks.add_task(asyncio.run, email_send(email_data))
            return new_booking
        
        except (MasterNotFoundError, ServiceNotFoundError, SlotNotAvailableError, InvalidBookingError):
            self.session.rollback()
            logging.warning(f"Ошибка при создании бронирования для мастера ID {payload.id_master} и услуги ID {payload.id_service}")
            raise
        except Exception as e:
            self.session.rollback()
            logging.critical(f"Неожиданная ошибка при создании бронирования: {e}")
            raise DatabaseError()
        
            
class SchedulesFunctions:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session

    def get_appointments(self, date, id_master):
        
        try:
            if isinstance(date, str):
                target_date = datetime.strptime(date, "%Y-%m-%d").date()
            else:
                target_date = date
            
            start_of_day = datetime.combine(target_date, datetime.min.time())  
            end_of_day = datetime.combine(target_date, datetime.max.time())    
            
            appointments = self.session.query(Books).filter(
                Books.date_time >= start_of_day,
                Books.date_time <= end_of_day,
                Books.id_master == id_master,
                Books.status.in_(ACTIVE_STATUSES)
            ).all()

            
            busy_slots = []
            
            for appointment in appointments:
                
                service = self.session.query(Services).filter(Services.id == appointment.id_service).first()
                
                
                master_service = self.session.query(MastersServices).filter(
                    MastersServices.id_master == appointment.id_master,
                    MastersServices.id_service == appointment.id_service
                ).first()
                
                if service and master_service:
                    
                    total_minutes = service.lead_time + master_service.time
                    start = appointment.date_time
                    
                    
                    end = start + timedelta(minutes=total_minutes) # type: ignore
                    
                    
                    busy_slots.append({
                        "start": start,
                        "end": end,
                        "start_str": start.strftime("%H:%M"),
                        "end_str": end.strftime("%H:%M"),
                        "duration": total_minutes
                    })
            
            
            busy_slots.sort(key=lambda x: x["start"])
            
            return busy_slots
        except Exception as e:
            logging.critical(f"Ошибка при получении занятых слотов для мастера ID {id_master} на дату {date}: {e}")
            raise DatabaseError()
    
    def get_free_slots(self,id_master,date, id_service, weekday):
        try:
            service_time = self.session.query(Services).filter(Services.id==id_service).first().lead_time# type: ignore
            added_time = self.session.query(MastersServices).filter(MastersServices.id_master==id_master, MastersServices.id_service==id_service).first().time# type: ignore
            current_schedule = self.session.query(Schedules).filter(Schedules.id_master==id_master, Schedules.weekday==weekday).first()
            start_lunch = current_schedule.start_of_lunch # type: ignore
            end_lunch = current_schedule.end_of_lunch# type: ignore
            if isinstance(date, str):
                day = datetime.strptime(date, "%Y-%m-%d").date()
            else:
                day = date.date() if hasattr(date, 'date') else date
            time_required = service_time + added_time
            free_slots = []
            start_lunch = datetime.combine(day, current_schedule.start_of_lunch)# type: ignore
            end_lunch = datetime.combine(day, current_schedule.end_of_lunch)# type: ignore
            
            get_appointments = self.get_appointments(date, id_master)
            if not get_appointments:
                current_start = datetime.combine(day, current_schedule.start)# type: ignore
                current_end = datetime.combine(day, current_schedule.end)# type: ignore
                
                while current_start  + timedelta(minutes=time_required) <= start_lunch:# type: ignore
                    free_slots.append({
                        "start": current_start,
                        "end": current_start + timedelta(minutes=time_required),# type: ignore
                        "start_str": current_start.strftime("%H:%M"),
                        "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")# type: ignore
                    })
                    current_start += timedelta(minutes=time_required) # type: ignore
                current_start = end_lunch
                while current_start  + timedelta(minutes=time_required) <= current_end:# type: ignore
                    free_slots.append({
                        "start": current_start,
                        "end": current_start + timedelta(minutes=time_required),# type: ignore
                        "start_str": current_start.strftime("%H:%M"),
                        "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")# type: ignore
                    })
                    current_start += timedelta(minutes=time_required) # type: ignore
                return free_slots
            
            first_appointment = get_appointments[0]
            if first_appointment["start"] > datetime.combine(day, current_schedule.start):# type: ignore
                current_start  =datetime.combine(day, current_schedule.start)# type: ignore
                current_end = first_appointment["end"]
                while current_start + timedelta(minutes=time_required) <= current_end:# type: ignore
                    slot_end = current_start + timedelta(minutes=time_required)# type: ignore
                    if slot_end <= start_lunch or current_start >= end_lunch:
                        free_slots.append({
                            "start": current_start,
                            "end": current_start + timedelta(minutes=time_required),# type: ignore
                            "start_str": current_start.strftime("%H:%M"),
                            "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")# type: ignore
                        })
                    current_start += timedelta(minutes=time_required)  # type: ignore
            
            for i in range(len(get_appointments)-1):
                current_appointment_end = get_appointments[i]["end"]
                next_appointment_start = get_appointments[i + 1]["start"]
                
                current_start = current_appointment_end
                while current_start + timedelta(minutes=time_required) <= next_appointment_start:# type: ignore
                    slot_end = current_start + timedelta(minutes=time_required)# type: ignore
                    if slot_end <= start_lunch or current_start >=  end_lunch:
                        free_slots.append({
                            "start": current_start,
                            "end": (current_start + timedelta(minutes=time_required)),# type: ignore
                            "start_str": current_start.strftime("%H:%M"),
                            "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")# type: ignore
                        })
                    current_start += timedelta(minutes=time_required)# type: ignore
            last_appointment = get_appointments[-1]
            if last_appointment["end"] < datetime.combine(day, current_schedule.end):# type: ignore
                current_start = last_appointment["end"]
                current_end = datetime.combine(day, current_schedule.end)# type: ignore
                while current_start + timedelta(minutes=time_required) <= current_end:# type: ignore
                    
                    slot_end = current_start + timedelta(minutes=time_required)# type: ignore
                    if slot_end <= start_lunch or current_start >=  end_lunch:
                        free_slots.append({
                            "start": current_start,
                            "end": current_start + timedelta(minutes=time_required),# type: ignore
                            "start_str": current_start.strftime("%H:%M"),
                            "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")# type: ignore
                        })
                    current_start += timedelta(minutes=time_required)# type: ignore
            
            return free_slots
        except Exception as e:
            logging.critical(f"Ошибка при получении свободных слотов для мастера ID {id_master} на дату {date} и услугу ID {id_service}: {e}")
            raise DatabaseError()