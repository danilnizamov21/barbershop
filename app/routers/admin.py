from fastapi import APIRouter, Depends
from app.repositories.admin_functions import AdminFunctions
from app.repositories.auth import auth
from app.schemas.admin import Create_Admin

router = APIRouter()


@router.post("/delete_master", dependencies=[Depends(auth.access_token_required)]) 
def delete_master(master_id: int, admin_functions: AdminFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    user_id = user_data.sub
    if user_id == 1:
        return admin_functions.delete_master(master_id)
    else:
        return {"error": "no role"}
    
@router.post("/create_master", dependencies=[Depends(auth.access_token_required)])
def create_master(payload: Create_Admin, role:int, admin_functions: AdminFunctions = Depends(),user_data=Depends(auth.access_token_required)):
    user_id = user_data.sub
    if user_id == 1:
        return admin_functions.create_master(payload, role)
    else:
        return {"error": "no role"}