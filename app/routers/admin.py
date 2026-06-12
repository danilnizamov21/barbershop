import logging

from fastapi import APIRouter, Depends
from app.core.log import configure_logging
from app.repositories.admin_functions import AdminFunctions
from app.repositories.auth import auth
from app.schemas.admin import Create_Admin

router = APIRouter()
configure_logging()

@router.delete("/delete_master", dependencies=[Depends(auth.access_token_required)]) 
def delete_master(master_id: int, admin_functions: AdminFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    try:
        user_id = int(user_data.sub)
    
       
        return admin_functions.delete_master(master_id,user_id)
        
    except Exception as e:
        logging.critical(f"ошибка при вызове ручки удалении мастера с ID {master_id}: {e}")
        return {"error": str(e)}
    
@router.post("/create_master", dependencies=[Depends(auth.access_token_required)])
def create_master(payload: Create_Admin, admin_functions: AdminFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    try:
        user_id = int(user_data.sub)
        return admin_functions.create_master(payload, user_id)
    except Exception as e:
        logging.critical(f"ошибка при вызове ручки создания мастера с данными {payload}: {e}")
        return {"error": str(e)}
