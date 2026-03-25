from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    age: Optional[int] = None
    condition: Optional[str] = None
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    age: Optional[int] = None
    condition: Optional[str] = None

    class Config:
        from_attributes = True


class SensorReadingCreate(BaseModel):
    user_id: int
    heart_rate: Optional[float] = None
    hrv: Optional[float] = None
    spo2: Optional[float] = None
    sleep_hours: Optional[float] = None
    skin_temp: Optional[float] = None
    hydration: Optional[float] = None


class SensorReadingResponse(BaseModel):
    id: int
    user_id: int
    heart_rate: Optional[float] = None
    hrv: Optional[float] = None
    spo2: Optional[float] = None
    sleep_hours: Optional[float] = None
    skin_temp: Optional[float] = None
    hydration: Optional[float] = None
    created_at: datetime

    class Config:
        from_attributes = True