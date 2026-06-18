

from pydantic import BaseModel, Field


class CreateComment(BaseModel):
    name: str = Field(..., min_length=2, max_length=35)
    surname: str = Field(...,min_length=2, max_length=35)
    
