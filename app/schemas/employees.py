from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional


class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    department: Optional[str] = None
    designation: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = "Active"


class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    department: Optional[str] = None
    designation: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = None


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    department: Optional[str]
    designation: Optional[str]
    phone: Optional[str]
    status: Optional[str]

    model_config = ConfigDict(from_attributes=True)
