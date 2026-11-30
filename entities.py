from datetime import datetime, timezone
from sqlalchemy import String, Integer, Float, Boolean, DateTime, ForeignKey, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base
def now(): return datetime.now(timezone.utc)
class User(Base):
    __tablename__="users"
    id: Mapped[int]=mapped_column(primary_key=True)
    email: Mapped[str]=mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str]=mapped_column(String(255))
    role: Mapped[str]=mapped_column(String(40), default="citizen")
    village_id: Mapped[int|None]=mapped_column(ForeignKey("villages.id"), nullable=True)
    is_active: Mapped[bool]=mapped_column(Boolean, default=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=now)
class Village(Base):
    __tablename__="villages"
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(160), unique=True)
    district: Mapped[str]=mapped_column(String(120), default="")
    latitude: Mapped[float|None]=mapped_column(Float, nullable=True)
    longitude: Mapped[float|None]=mapped_column(Float, nullable=True)
class Station(Base):
    __tablename__="stations"
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(160))
    village_id: Mapped[int]=mapped_column(ForeignKey("villages.id"), index=True)
    water_watch_cm: Mapped[float]=mapped_column(Float, default=100.0)
    water_warning_cm: Mapped[float]=mapped_column(Float, default=150.0)
    water_critical_cm: Mapped[float]=mapped_column(Float, default=200.0)
    reference_note: Mapped[str]=mapped_column(String(300), default="Set locally after calibration")
    is_active: Mapped[bool]=mapped_column(Boolean, default=True)
class Device(Base):
    __tablename__="devices"
    id: Mapped[int]=mapped_column(primary_key=True)
    device_uid: Mapped[str]=mapped_column(String(100), unique=True, index=True)
    station_id: Mapped[int]=mapped_column(ForeignKey("stations.id"), index=True)
    token_hash: Mapped[str]=mapped_column(String(64))
    firmware_version: Mapped[str]=mapped_column(String(60), default="unknown")
    last_seen: Mapped[datetime|None]=mapped_column(DateTime(timezone=True), nullable=True)
    is_active: Mapped[bool]=mapped_column(Boolean, default=True)
class Reading(Base):
    __tablename__="readings"
    __table_args__=(UniqueConstraint("device_id","reading_uid",name="uq_device_reading_uid"),)
    id: Mapped[int]=mapped_column(primary_key=True)
    device_id: Mapped[int]=mapped_column(ForeignKey("devices.id"), index=True)
    station_id: Mapped[int]=mapped_column(ForeignKey("stations.id"), index=True)
    reading_uid: Mapped[str]=mapped_column(String(100))
    measurement: Mapped[str]=mapped_column(String(60), index=True)
    value: Mapped[float]=mapped_column(Float)
    unit: Mapped[str]=mapped_column(String(30))
    device_time: Mapped[datetime]=mapped_column(DateTime(timezone=True))
    received_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=now)
    valid: Mapped[bool]=mapped_column(Boolean, default=True)
    quality_note: Mapped[str]=mapped_column(String(300), default="")
    rssi: Mapped[int|None]=mapped_column(Integer, nullable=True)
class Alert(Base):
    __tablename__="alerts"
    id: Mapped[int]=mapped_column(primary_key=True)
    village_id: Mapped[int]=mapped_column(ForeignKey("villages.id"), index=True)
    station_id: Mapped[int]=mapped_column(ForeignKey("stations.id"), index=True)
    category: Mapped[str]=mapped_column(String(60))
    severity: Mapped[str]=mapped_column(String(30))
    description: Mapped[str]=mapped_column(Text)
    status: Mapped[str]=mapped_column(String(40), default="pending_review")
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=now)

class UserSession(Base):
    __tablename__="user_sessions"
    id: Mapped[int]=mapped_column(primary_key=True)
    token_hash: Mapped[str]=mapped_column(String(64), unique=True, index=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    expires_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), index=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=now)
