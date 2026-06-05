from pydantic import BaseModel

class Create_Schedule(BaseModel):
    id_master: int
    weekday: str
    start_time: str
    end_time: str
    start_of_lunch: str
    end_of_lunch: str

class Update_Schedule(BaseModel):
    id: int
    id_master: int
    weekday: str
    start_time: str
    end_time: str
    start_of_lunch: str
    end_of_lunch: str