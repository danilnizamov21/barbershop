

import logging

from fastapi import APIRouter, Depends

from app.core.log import configure_logging
from app.services.notification_service import NotificationService
router = APIRouter()
configure_logging()
@router.get("/{jwt}")
def confirm(jwt: str, confirm: NotificationService = Depends()):
    try:
        decode =  confirm.decode_jwt(jwt)
        id = int(decode["id"])
        confirm.confirm_or_cancel_booking(id, decode["status"])
        return {"message": "access"}
    except Exception as e:
        logging.critical(f"ошибка ручки confirm jwt:{jwt}: {e}")
        return{"message": "ошибка при подтверждении/отмене"}
        