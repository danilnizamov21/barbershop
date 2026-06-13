from pydantic import BaseModel, Field

class Create_Admin(BaseModel):
    name: str = Field(...,min_length=1, max_length=50)
    surname: str = Field(...,min_length=1, max_length=50)
    password: str = Field(...,min_length=8, max_length=100)
    role: int

class Login(BaseModel):
    firstname: str = Field(...,min_length=1, max_length=50)
    surname: str = Field(...,min_length=1, max_length=50)
    password: str 