

from fastapi import APIRouter, Depends

from app.services.notification_service import NotificationService
router = APIRouter()

@router.get("/confirm/{jwt}")
def confirm(jwt: str, confirm: NotificationService = Depends()):
    return confirm.decode_jwt(jwt)