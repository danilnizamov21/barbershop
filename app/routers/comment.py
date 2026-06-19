from app.repositories.user_functions import UserFunctions
from fastapi import APIRouter, Depends
router = APIRouter()

@router.post("/create_comment")
def create_comment(number: str, content:str, uf: UserFunctions = Depends()):
    try:
        return uf.create_comment(number, content)
    except Exception as e:
        return {"error": {e}}


@router.get("/get_all_comments")
def get_all_comments(uf: UserFunctions = Depends()):
    try:
        return uf.get_all_comments()
    except Exception as e:
        return {"error": {e}}