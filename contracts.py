from datetime import datetime, timezone
from pydantic import BaseModel, EmailStr, Field, ConfigDict
class RegisterIn(BaseModel): email: EmailStr; password: str=Field(min_length=12,max_length=128); village_id: int|None=None
class LoginIn(BaseModel): email: EmailStr; password: str
class UserOut(BaseModel): model_config=ConfigDict(from_attributes=True); id:int; email:str; role:str; village_id:int|None
class DeviceCreate(BaseModel): device_uid:str=Field(min_length=3,max_length=100); station_id:int; firmware_version:str="unknown"
class DeviceCreated(BaseModel): device_uid:str; token:str
class ReadingIn(BaseModel):
    reading_uid:str=Field(min_length=8,max_length=100)
    measurement:str=Field(pattern=r"^[a-z][a-z0-9_]{1,59}$")
    value:float
    unit:str=Field(min_length=1,max_length=30)
    device_time:datetime
    valid:bool=True
    quality_note:str=""
    rssi:int|None=None
    firmware_version:str="unknown"
class ReadingOut(BaseModel): id:int; measurement:str; value:float; unit:str; valid:bool; received_at:datetime
class RiskOut(BaseModel): level:str; explanation:str; reading_id:int|None; freshness:str
