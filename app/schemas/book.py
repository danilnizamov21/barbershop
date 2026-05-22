from datetime import datetime

from pydantic import BaseModel

class Create_Book(BaseModel):
    id_master: int
    id_service: int
    date_time: datetime
    name: str
    surname: str
    email: str
    number: int