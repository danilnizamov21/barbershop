from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
from app.core.session import engine, Base
from app.routers.booking import router as booking
from app.routers.master import router as master
from app.routers.auth import router as auth
from app.routers.admin import router as admin
from app.routers.comment import router as comment
from app.models.service import Services
from app.models.masters import Master
from app.models.masters_service import MastersServices
from app.models.books import Books
from app.models.schedules import Schedules
from fastapi import FastAPI
from starlette.responses import JSONResponse
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List




app = FastAPI()
Base.metadata.create_all(bind=engine)
app.mount("/photos", StaticFiles(directory="app/photos"), name="photos")
app.include_router(booking,prefix="/user",tags=["User"])
app.include_router(master,prefix="/master",tags=["Master"])
app.include_router(auth,prefix="/auth",tags=["Auth"])
app.include_router(admin,prefix="/admin",tags=["Admin"])
app.include_router(comment,prefix="/comments",tags=["Comment"])

class EmailSchema(BaseModel):
    email: List[EmailStr]


conf = ConnectionConfig(
    MAIL_USERNAME = "test.example90@mail.ru",      # Ваш email
    MAIL_PASSWORD = "",  # Сгенерированный пароль
    MAIL_FROM = "test.example90@mail.ru",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.mail.ru",
    MAIL_FROM_NAME = "barbershop",
    MAIL_STARTTLS = True,  # Важно для SSL
    MAIL_SSL_TLS = False,    # Включаем SSL
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = False
)




@app.post("/email")
async def simple_send(email: EmailSchema) -> JSONResponse:
    html = """<p>Hi this test mail, thanks for using Fastapi-mail</p> """

    message = MessageSchema(
        subject="Fastapi-Mail module",
        recipients=email.dict().get("email"),
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return JSONResponse(status_code=200, content={"message": "email has been sent"})


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
