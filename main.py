from fastapi import FastAPI
from app.routers.booking import router as booking
import uvicorn 
app = FastAPI()

app.include_router(booking,prefix="/test",tags=["test"])

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)