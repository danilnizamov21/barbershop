from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
from app.core.session import SessionLocal, engine, Base
from app.routers.booking import router as booking
from app.routers.master import router as master
from app.routers.auth import router as auth
from app.routers.admin import router as admin
from app.routers.comment import router as comment
from app.routers.confirm import router as confirm
from app.models.service import Services
from app.models.masters import Master
from app.models.masters_service import MastersServices
from app.models.books import Books
from app.models.schedules import Schedules
from app.services.notification_service import NotificationService
from fastapi.middleware.cors import CORSMiddleware

from app.jobs.scheduler import start_scheduler, stop_scheduler

@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()

    yield
    stop_scheduler()



app = FastAPI(lifespan=lifespan)


Base.metadata.create_all(bind=engine)

app.mount("/photos", StaticFiles(directory="app/photos"), name="photos")
app.include_router(confirm,prefix="/confirm", tags=["Confirm"])
app.include_router(booking,prefix="/user",tags=["User"])
app.include_router(master,prefix="/master",tags=["Master"])
app.include_router(auth,prefix="/auth",tags=["Auth"])
app.include_router(admin,prefix="/admin",tags=["Admin"])
app.include_router(comment,prefix="/comments",tags=["Comment"])
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# f
 

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
