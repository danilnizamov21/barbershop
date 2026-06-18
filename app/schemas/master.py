from pydantic import BaseModel

class Create_Schedule(BaseModel):
    weekday: str
    start_time: str
    end_time: str
    start_of_lunch: str
    end_of_lunch: str

class Update_Schedule(BaseModel):
    start_time: str
    end_time: str
    start_of_lunch: str
    end_of_lunch: str

class AddMasterService(BaseModel):
    id_service: int
    added_value: int | None
    time: int | None

class UpdateServiceMaster(BaseModel):
    id_service: int
    added_value: int | None
    time: int | None

class MasterResponse(BaseModel):
    id: int
    name: str
    surname: str
    class Config:
        from_attributes = True