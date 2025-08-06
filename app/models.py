from sqlmodel import SQLModel, Field, Relationship, JSON, Column
from datetime import datetime, date
from typing import Optional, List, Dict
from enum import Enum


# Enums for type safety
class ReminderType(str, Enum):
    FOLLOW_UP = "follow_up"
    BIRTHDAY = "birthday"
    ANNIVERSARY = "anniversary"
    CUSTOM = "custom"


class ReminderStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    DISMISSED = "dismissed"


# Persistent models (stored in database)
class Contact(SQLModel, table=True):
    __tablename__ = "contacts"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=200)
    email: Optional[str] = Field(default=None, max_length=255)
    phone: Optional[str] = Field(default=None, max_length=50)
    company: Optional[str] = Field(default=None, max_length=200)
    job_title: Optional[str] = Field(default=None, max_length=200)
    birthday: Optional[date] = Field(default=None)
    anniversary: Optional[date] = Field(default=None)
    notes: str = Field(default="", max_length=5000)
    last_contacted: Optional[datetime] = Field(default=None)
    tags: List[str] = Field(default=[], sa_column=Column(JSON))
    social_media: Dict[str, str] = Field(
        default={}, sa_column=Column(JSON)
    )  # e.g., {"linkedin": "url", "twitter": "handle"}
    address: Optional[str] = Field(default=None, max_length=500)
    is_favorite: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    reminders: List["Reminder"] = Relationship(back_populates="contact")
    interactions: List["Interaction"] = Relationship(back_populates="contact")


class Reminder(SQLModel, table=True):
    __tablename__ = "reminders"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    description: str = Field(default="", max_length=1000)
    reminder_type: ReminderType = Field(default=ReminderType.CUSTOM)
    reminder_date: datetime
    status: ReminderStatus = Field(default=ReminderStatus.PENDING)
    contact_id: Optional[int] = Field(default=None, foreign_key="contacts.id")
    is_recurring: bool = Field(default=False)
    recurrence_pattern: Optional[str] = Field(default=None, max_length=100)  # e.g., "yearly", "monthly"
    completed_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    contact: Optional[Contact] = Relationship(back_populates="reminders")


class Interaction(SQLModel, table=True):
    __tablename__ = "interactions"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    contact_id: int = Field(foreign_key="contacts.id")
    interaction_type: str = Field(max_length=50)  # e.g., "call", "meeting", "email", "text"
    subject: str = Field(max_length=300)
    notes: str = Field(default="", max_length=5000)
    interaction_date: datetime = Field(default_factory=datetime.utcnow)
    duration_minutes: Optional[int] = Field(default=None)
    location: Optional[str] = Field(default=None, max_length=200)
    follow_up_needed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    contact: Contact = Relationship(back_populates="interactions")


# Non-persistent schemas (for validation, forms, API requests/responses)
class ContactCreate(SQLModel, table=False):
    name: str = Field(max_length=200)
    email: Optional[str] = Field(default=None, max_length=255)
    phone: Optional[str] = Field(default=None, max_length=50)
    company: Optional[str] = Field(default=None, max_length=200)
    job_title: Optional[str] = Field(default=None, max_length=200)
    birthday: Optional[date] = Field(default=None)
    anniversary: Optional[date] = Field(default=None)
    notes: str = Field(default="", max_length=5000)
    tags: List[str] = Field(default=[])
    social_media: Dict[str, str] = Field(default={})
    address: Optional[str] = Field(default=None, max_length=500)
    is_favorite: bool = Field(default=False)


class ContactUpdate(SQLModel, table=False):
    name: Optional[str] = Field(default=None, max_length=200)
    email: Optional[str] = Field(default=None, max_length=255)
    phone: Optional[str] = Field(default=None, max_length=50)
    company: Optional[str] = Field(default=None, max_length=200)
    job_title: Optional[str] = Field(default=None, max_length=200)
    birthday: Optional[date] = Field(default=None)
    anniversary: Optional[date] = Field(default=None)
    notes: Optional[str] = Field(default=None, max_length=5000)
    tags: Optional[List[str]] = Field(default=None)
    social_media: Optional[Dict[str, str]] = Field(default=None)
    address: Optional[str] = Field(default=None, max_length=500)
    is_favorite: Optional[bool] = Field(default=None)
    last_contacted: Optional[datetime] = Field(default=None)


class ReminderCreate(SQLModel, table=False):
    title: str = Field(max_length=200)
    description: str = Field(default="", max_length=1000)
    reminder_type: ReminderType = Field(default=ReminderType.CUSTOM)
    reminder_date: datetime
    contact_id: Optional[int] = Field(default=None)
    is_recurring: bool = Field(default=False)
    recurrence_pattern: Optional[str] = Field(default=None, max_length=100)


class ReminderUpdate(SQLModel, table=False):
    title: Optional[str] = Field(default=None, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    reminder_type: Optional[ReminderType] = Field(default=None)
    reminder_date: Optional[datetime] = Field(default=None)
    status: Optional[ReminderStatus] = Field(default=None)
    contact_id: Optional[int] = Field(default=None)
    is_recurring: Optional[bool] = Field(default=None)
    recurrence_pattern: Optional[str] = Field(default=None, max_length=100)


class InteractionCreate(SQLModel, table=False):
    contact_id: int
    interaction_type: str = Field(max_length=50)
    subject: str = Field(max_length=300)
    notes: str = Field(default="", max_length=5000)
    interaction_date: datetime = Field(default_factory=datetime.utcnow)
    duration_minutes: Optional[int] = Field(default=None)
    location: Optional[str] = Field(default=None, max_length=200)
    follow_up_needed: bool = Field(default=False)


class InteractionUpdate(SQLModel, table=False):
    interaction_type: Optional[str] = Field(default=None, max_length=50)
    subject: Optional[str] = Field(default=None, max_length=300)
    notes: Optional[str] = Field(default=None, max_length=5000)
    interaction_date: Optional[datetime] = Field(default=None)
    duration_minutes: Optional[int] = Field(default=None)
    location: Optional[str] = Field(default=None, max_length=200)
    follow_up_needed: Optional[bool] = Field(default=None)


# Response schemas for API endpoints
class ContactResponse(SQLModel, table=False):
    id: int
    name: str
    email: Optional[str]
    phone: Optional[str]
    company: Optional[str]
    job_title: Optional[str]
    birthday: Optional[date]
    anniversary: Optional[date]
    notes: str
    last_contacted: Optional[datetime]
    tags: List[str]
    social_media: Dict[str, str]
    address: Optional[str]
    is_favorite: bool
    created_at: datetime
    updated_at: datetime

    # Include counts for related data
    reminders_count: Optional[int] = Field(default=None)
    interactions_count: Optional[int] = Field(default=None)


class ReminderResponse(SQLModel, table=False):
    id: int
    title: str
    description: str
    reminder_type: ReminderType
    reminder_date: datetime
    status: ReminderStatus
    contact_id: Optional[int]
    is_recurring: bool
    recurrence_pattern: Optional[str]
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime

    # Include contact name if associated
    contact_name: Optional[str] = Field(default=None)


class InteractionResponse(SQLModel, table=False):
    id: int
    contact_id: int
    interaction_type: str
    subject: str
    notes: str
    interaction_date: datetime
    duration_minutes: Optional[int]
    location: Optional[str]
    follow_up_needed: bool
    created_at: datetime

    # Include contact name
    contact_name: Optional[str] = Field(default=None)
