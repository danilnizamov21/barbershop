from app.repositories.user_functions import UserFunctions
from fastapi import APIRouter, Depends
router = APIRouter()
@router.post("/check_number")
def creaate_comment(number: str, content:str, uf: UserFunctions = Depends()):
    try:
        uf.create_comment(number, content)
    except Exception as e:
        return {"error": {e}}


