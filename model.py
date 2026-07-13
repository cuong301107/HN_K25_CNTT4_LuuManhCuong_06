from fastapi import FastAPI
from pydantic import BaseModel, Field

class borrow(BaseModel):
    id: str = Field(min_length=1)
    student_name: str = Field(min_length=1)
    book_title: str = Field(min_length=1)
    borrow_date: str = Field(min_length= 1)
    status: str = Field(min_length=1)
    
class Response_apt(BaseModel):
    startuscode : str
    errol :str
    messenger:str
    data: any
    