from pydantic import BaseModel

class MastersWithService(BaseModel):
    name: str
    surname: str
    price: int
    lead_time: int
    
class ServicesFromMaster(BaseModel):
    name: str
    price: int
    time: int