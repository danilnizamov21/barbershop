from pydantic import BaseModel, Field

class MastersWithService(BaseModel):
    name: str = Field(...,min_length=1, max_length=100)
    surname: str = Field(...,min_length=1, max_length=100)
    price: int
    lead_time: int
    
class ServicesFromMaster(BaseModel):
    name: str = Field(...,min_length=1, max_length=100)
    price: int
    time: int

class Create_Update_Service(BaseModel):
    name: str = Field(...,min_length=1, max_length=50)
    price: int
    lead_time: int
