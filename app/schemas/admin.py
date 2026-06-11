from pydantic import BaseModel

class Create_Admin(BaseModel):
    name: str
    surname: str
    password: str
    role: int