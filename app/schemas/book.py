from datetime import datetime

from pydantic import BaseModel, EmailStr, Field

class Create_Book(BaseModel):
    id_master: int
    id_service: int
    date_time: datetime
    name: str = Field(..., min_length=1, max_length=50)
    surname: str = Field(..., min_length=1, max_length=50)
    email: EmailStr
    number: str = Field(..., pattern=r'^\+?7?\d{10}$')