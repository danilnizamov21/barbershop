from fastapi import APIRouter, Depends, Response
from app.core.get_db import get_database
from app.models.books import Books
from app.repositories.auth import Auth


router = APIRouter()

@router.post("/login")
def login(response: Response, firstname:str, surname:str, password:str, auth: Auth = Depends()):
    token = auth.login(firstname, surname, password)
    response.set_cookie(key="access_token", value=token, httponly=True) # type: ignore
    return {"access_token": token}
@router.post("/register")

def register(firstname:str, surname:str, password:str, auth: Auth = Depends()):
    auth.register(firstname, surname, password)
    return {"message": "пользователь зарегистрирован"}