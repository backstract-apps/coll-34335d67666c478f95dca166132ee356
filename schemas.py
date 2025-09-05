from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None
    class Config:
        from_attributes = True


class Applications(BaseModel):
    student_id: Optional[int]=None
    submission_date: Optional[Any]=None
    program: Optional[str]=None
    status: Optional[str]=None
    details: Optional[str]=None


class ReadApplications(BaseModel):
    student_id: Optional[int]=None
    submission_date: Optional[Any]=None
    program: Optional[str]=None
    status: Optional[str]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True


class User(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    phone: Optional[str]=None


class ReadUser(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    phone: Optional[str]=None
    class Config:
        from_attributes = True




class PostStudents(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None
    personal_data: Optional[str]=None

    class Config:
        from_attributes = True



class PostApplications(BaseModel):
    student_id: Optional[int]=None
    submission_date: Optional[str]=None
    program: Optional[str]=None
    status: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicationsApplicationId(BaseModel):
    application_id: Optional[int]=None
    student_id: Optional[int]=None
    submission_date: Optional[str]=None
    program: Optional[str]=None
    status: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PostUser(BaseModel):
    name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=100)
    phone: str = Field(..., max_length=100)

    class Config:
        from_attributes = True

