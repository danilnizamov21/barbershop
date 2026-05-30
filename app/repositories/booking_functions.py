from datetime import date, datetime, timedelta

from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.get_db import get_database
from app.models.books import Books
from app.models.masters import Master
from app.models.masters_service import MastersServices
from app.models.schedules import Schedules
from app.models.service import Services
from app.schemas.book import Create_Book
from app.schemas.services import MastersWithService, ServicesFromMaster

class BookingFunctions:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session

    def get_all_masters(self):
        return self.session.query(Master).all()
    
    def get_all_services(self):
        return self.session.query(Services).all()
    
    def get_master_services(self, id: int):
        get_masters_services_table = self.session.query(MastersServices).filter(MastersServices.id_master==id).all() #переменная для получения промежуточной таблицы так кака в ней храним id причвески и id парикмахера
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
    
    def get_service_masters(self, id: int):
        masters_services = self.session.query(MastersServices).filter(MastersServices.id_service==id).all()
        service = self.session.query(Services).filter(Services.id==id).first()
        
        result = []
        for ms in masters_services:
            master = self.session.query(Master).filter(Master.id == ms.id_master).first()
            if master: 
                result.append(MastersWithService(
                    name=master.name, # type: ignore
                    surname=master.surname, # pyright: ignore[reportArgumentType]
                    price=ms.added_value+service.price, # type: ignore
                    lead_time=ms.time + service.lead_time # type: ignore
                ))

        return result
    

    def create_booking(self, payload: Create_Book):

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
        self.session.add(new_booking)
        self.session.commit()
        return new_booking
    
    

class SchedulesFunctions:
    def __init__(self, session: Session = Depends(get_database)):
        self.session = session

    def get_appointments(self, date, id_master):
        
        if isinstance(date, str):
            target_date = datetime.strptime(date, "%Y-%m-%d").date()
        else:
            target_date = date
        
        start_of_day = datetime.combine(target_date, datetime.min.time())  
        end_of_day = datetime.combine(target_date, datetime.max.time())    
        
        appointments = self.session.query(Books).filter(
            Books.date_time >= start_of_day,
            Books.date_time <= end_of_day,
            Books.id_master == id_master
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
                
                # Время начала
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
    
    def get_free_slots(self,id_master,date, id_service, weekday):
        service_time = self.session.query(Services).filter(Services.id==id_service).first().lead_time
        added_time = self.session.query(MastersServices).filter(MastersServices.id_master==id_master, MastersServices.id_service==id_service).first().time
        current_schedule = self.session.query(Schedules).filter(Schedules.id_master==id_master, Schedules.weekday==weekday).first()
        day = datetime.strptime(date, "%Y-%m-%d").date()
        time_required = service_time + added_time
        free_slots = []

        get_appointments = self.get_appointments(date, id_master)
        if not get_appointments:
            current_start = datetime.combine(day, current_schedule.start)
            current_end = datetime.combine(day, current_schedule.end)
            while current_start  + timedelta(minutes=time_required) <= current_end:
                free_slots.append({
                    "start": current_start,
                    "end": current_start + timedelta(minutes=time_required),
                    "start_str": current_start.strftime("%H:%M"),
                    "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")
                })
                current_start += timedelta(minutes=time_required) 
            return free_slots
        
        first_appointment = get_appointments[0]
        if first_appointment["start"] > datetime.combine(day, current_schedule.start):
            current_start  =datetime.combine(day, current_schedule.start)
            current_end = first_appointment["end"]
            while current_start + timedelta(minutes=time_required) <= current_end:
                free_slots.append({
                    "start": current_start,
                    "end": current_start + timedelta(minutes=time_required),
                    "start_str": current_start.strftime("%H:%M"),
                    "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")
                })
                current_start += timedelta(minutes=time_required)  
        
        for i in range(len(get_appointments) - 1):
            current_appointment_end = datetime.combine(day, get_appointments[i]["end"])
            next_appointment_start = datetime.combine(day, get_appointments[i + 1]["start"])
            
            current_start = current_appointment_end
            while current_start + timedelta(minutes=time_required) <= next_appointment_start:
                free_slots.append({
                    "start": current_start.time(),
                    "end": (current_start + timedelta(minutes=time_required)).time(),
                    "start_str": current_start.strftime("%H:%M"),
                    "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")
                })
                current_start += timedelta(minutes=time_required)
        last_appointment = get_appointments[-1]
        if last_appointment["end"] < datetime.combine(day, current_schedule.end):
            current_start = last_appointment["end"]
            current_end = datetime.combine(day, current_schedule.end)
            while current_start + timedelta(minutes=time_required) <= current_end:
                free_slots.append({
                    "start": current_start,
                    "end": current_start + timedelta(minutes=time_required),
                    "start_str": current_start.strftime("%H:%M"),
                    "end_str": (current_start + timedelta(minutes=time_required)).strftime("%H:%M")
                })
                current_start += timedelta(minutes=time_required)
        print(get_appointments)
        print(free_slots)
        return free_slots