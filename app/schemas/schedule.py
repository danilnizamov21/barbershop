from pydantic import BaseModel

class Create_Schedule(BaseModel):
    id_master: int
    weekday: str
    start_time: str
    end_time: str