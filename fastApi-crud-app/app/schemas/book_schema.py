from pydantic import BaseModel #pydantic used for request parsing,response formating , type checking , validation

class BookCreate(BaseModel):
    title: str
    author: str
    description: str | None = None # none means optional user able to send data without description  box 

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    description: str | None = None

    class Config:
        from_attributes = True # Take data from object attributes and convert it into response JSON
        