"""
Database models for Amal Muslim Reminder Bot
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum as SQLEnum, Text
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime
import enum

Base = declarative_base()


class EventType(str, enum.Enum):
    """Islamic event categories"""
    PUASA_SUNNAH = "puasa_sunnah"
    HARI_BESAR = "hari_besar"
    RAMADHAN = "ramadhan"
    
    # Puasa Sunnah types
    SENIN_KAMIS = "senin_kamis"
    AYYAMUL_BIDH = "ayyamul_bidh"
    ARAFAH = "arafah"
    ASYURA = "asyura"
    SYAWAL = "syawal"
    
    # Hari Besar Islam
    IDUL_FITRI = "idul_fitri"
    IDUL_ADHA = "idul_adha"
    ISRA_MIRAJ = "isra_miraj"
    MAULID_NABI = "maulid_nabi"
    TAHUN_BARU_HIJRIAH = "tahun_baru_hijriah"


class User(Base):
    """User model storing Telegram user information"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, nullable=True)
    first_name = Column(String, nullable=True)
    last_name = Column(String, nullable=True)
    timezone = Column(String, default="Asia/Jakarta")
    ics_token = Column(String, unique=True, index=True, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    preferences = relationship("UserPreference", back_populates="user", cascade="all, delete-orphan")


class UserPreference(Base):
    """User preferences for reminders and events"""
    __tablename__ = "user_preferences"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    event_type = Column(SQLEnum(EventType), nullable=False)
    reminder_time = Column(String, default="H-1")  # H-1, 3_hours, 1_hour
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="preferences")


class IslamicEvent(Base):
    """Islamic events calendar"""
    __tablename__ = "islamic_events"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    title_arabic = Column(String, nullable=True)
    hijri_date = Column(String, nullable=True)  # e.g., "9 Dzul Hijjah 1447"
    gregorian_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=True)
    category = Column(SQLEnum(EventType), nullable=False)
    description = Column(Text, nullable=True)
    is_recurring = Column(Boolean, default=False)
    recurring_pattern = Column(String, nullable=True)  # yearly, monthly, weekly
    content_id = Column(Integer, ForeignKey("reminder_contents.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    content = relationship("ReminderContent", back_populates="events")


class ReminderContent(Base):
    """Educational content for reminders"""
    __tablename__ = "reminder_contents"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    virtue = Column(Text, nullable=True)  # Keutamaan
    hadith = Column(Text, nullable=True)
    hadith_source = Column(String, nullable=True)  # e.g., "HR Muslim"
    quran_verse = Column(Text, nullable=True)
    quran_reference = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    events = relationship("IslamicEvent", back_populates="content")


class ReminderLog(Base):
    """Log of sent reminders"""
    __tablename__ = "reminder_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    event_id = Column(Integer, ForeignKey("islamic_events.id"), nullable=False)
    sent_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="sent")  # sent, failed, pending
    error_message = Column(Text, nullable=True)
