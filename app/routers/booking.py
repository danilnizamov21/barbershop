

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.get_db import get_database
from app.models.service import Services
from app.models.masters import Master
from app.schemas.services import MastersWithService, ServicesFromMaster
from app.models.masters_service import MastersServices 
router = APIRouter()


@router.get("/get_all_services")
def get_all_services(db:Session=Depends(get_database)):
    services = db.query(Services).all()
    return services

@router.get("/get_all_masters")
def get_all_masters(db:Session=Depends(get_database)):
    masters = db.query(Master).all()
    return masters

@router.get("/master_services/{id}")
def get_master_services(id:int, db:Session=Depends(get_database)):
    get_masters_services_table = db.query(MastersServices).filter(MastersServices.id_master==id).all() #переменная для получения промежуточной таблицы так кака в ней храним id причвески и id парикмахера
    result = []
    for ms in get_masters_services_table:
        service = db.query(Services).filter(Services.id == ms.id_service).first()
        if service:
            result.append(ServicesFromMaster(
                name=service.name, # type: ignore
                price=ms.added_value+service.price, # type: ignore
                time=ms.time + service.lead_time # type: ignore
            ))
    return result

@router.get("/service/{id}")
def get_service_masters(id: int, db:Session=Depends(get_database)):
    masters_services = db.query(MastersServices).filter(MastersServices.id_service==id).all()
    service = db.query(Services).filter(Services.id==id).first()
    
    result = []
    for ms in masters_services:
        master = db.query(Master).filter(Master.id == ms.id_master).first()
        if master: 
            result.append(MastersWithService(
                name=master.name, # type: ignore
                surname=master.surname, # pyright: ignore[reportArgumentType]
                price=ms.added_value+service.price, # type: ignore
                lead_time=ms.time + service.lead_time # type: ignore
            ))

    return result

