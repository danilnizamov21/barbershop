from fastapi import FastAPI
import uvicorn
from app.core.session import engine, Base
from app.routers.booking import router as booking
from app.models.service import Services
from app.models.masters import Master
from app.models.masters_service import MastersServices
from app.models.books import Books
from app.models.schedules import Schedules
app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(booking,prefix="/user",tags=["User"])





if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
