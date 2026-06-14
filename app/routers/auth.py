import logging

from fastapi import APIRouter, Depends, Response
from app.core.get_db import get_database
from app.models.books import Books
from app.repositories.auth import Auth
from app.core.log import configure_logging
from app.schemas.admin import Login
router = APIRouter()
configure_logging()
@router.post("/login")
def login(response: Response,payload: Login, auth: Auth = Depends()):
    try:
        token = auth.login(payload)
        response.set_cookie(key="access_token", value=token, httponly=True) # type: ignore
        return {"access_token": token}
    except Exception as e:
        logging.critical(f"Не удалось войти: {payload.firstname} | {payload.surname} с ошибкой: {e}")


@router.post("/logout")
def logout(response:Response):
    try:
        response.delete_cookie("access_token")
        return {"message": "вы вышли из системы"}
    except Exception as e:
        logging.critical(f"Ошибка при выходе: {e}")