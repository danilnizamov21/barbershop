from datetime import datetime
import logging

from fastapi import APIRouter, Depends, UploadFile
from app.core.log import configure_logging
from app.services.admin_functions import AdminFunctions
from app.services.auth import auth
from app.schemas.admin import Create_Admin
from app.schemas.services import Create_Update_Service
from app.services.notification_service import NotificationService

router = APIRouter()
configure_logging()

@router.delete("/delete_master", dependencies=[Depends(auth.access_token_required)]) 
def delete_master(master_id: int, admin_functions: AdminFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    try:
        user_id = int(user_data.sub)
    
       
        return admin_functions.delete_master(master_id,user_id)
        
    except Exception as e:
        logging.critical(f"ошибка при вызове ручки удалении мастера с ID {master_id}: {e}")
        return {"message": "delte_master error"}
    
@router.post("/create_master", dependencies=[Depends(auth.access_token_required)])
def create_master(payload: Create_Admin, admin_functions: AdminFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    try:
        user_id = int(user_data.sub)
        return admin_functions.create_master(payload, user_id)
    except Exception as e:
        logging.critical(f"ошибка при вызове ручки создания мастера с данными {payload}: {e}")
        return {"message": "create_master error"}

@router.post("/create_service",  dependencies=[Depends(auth.access_token_required)])
def create_service(payload: Create_Update_Service,admin_functions: AdminFunctions = Depends(), user_data=Depends(auth.access_token_required)):
    try:
         user_id = int(user_data.sub)
         return admin_functions.add_new_service(user_id,payload)
    except Exception as e:
        logging.critical(f"ошибка при вызове ручки создания услуги с данными {payload}: {e}")
        return {"message": "craete_service error"}

@router.put("/update_service",  dependencies=[Depends(auth.access_token_required)])
def update_service(service_id:int,payload: Create_Update_Service,admin_functions: AdminFunctions = Depends(), user_data=Depends(auth.access_token_required)):
    try:
         user_id = int(user_data.sub)
         return admin_functions.update_service(user_id,service_id,payload)
    except Exception as e:
        logging.critical(f"ошибка при вызове ручки обновления услуги с данными {payload}: {e}")
        return {"message": "update_service error"}
@router.post("/change_status_for_service" ,dependencies=[Depends(auth.access_token_required)])
def change_status_service(service_id:int,status:int,admin_functions: AdminFunctions = Depends(), user_data=Depends(auth.access_token_required)):
    try:
         user_id = int(user_data.sub)
         return admin_functions.change_status_service(user_id,service_id,status)
    except Exception as e:
        logging.critical(f"ошибка при вызове ручки изменении статуса услуги: {service_id}: {e}")
        return {"message": "update_service error"}

@router.post("/save_photos",dependencies=[Depends(auth.access_token_required)])
def save_photos(uploadfile:UploadFile,admin_functions: AdminFunctions = Depends(), user_data=Depends(auth.access_token_required)):
    try:
        user_id = int(user_data.sub)
        photo_id =admin_functions.save_photos(user_id, uploadfile)
    
        if photo_id: # type: ignore
            return {"id": photo_id, "message": "Загружено"}
    except Exception as e:
        return None
    
@router.get("/get_all_photos")
def get_all_photos(service: AdminFunctions=Depends()):
    try: 
        return service.get_all_photos()
    except:
        return None

# @router.get("/get_tokens")
# def get_tokens(date: datetime, ns: NotificationService = Depends()):
#     return ns.get_books(date)