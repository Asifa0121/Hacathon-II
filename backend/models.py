"""
Database models for the Todo App Phase II.
Defines User and Task entities using SQLModel.
"""
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
import uuid


class UserBase(SQLModel):
    """Base model for User with common fields."""
    email: str = Field(unique=True, nullable=False, max_length=255)


class User(UserBase, table=True):
    """User entity for authentication and task ownership."""
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, nullable=False, max_length=255)
    password_hash: str = Field(nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to tasks
    tasks: list["Task"] = Relationship(back_populates="user")


class UserRead(UserBase):
    """Schema for reading user data."""
    id: int
    created_at: datetime
    updated_at: datetime


class UserCreate(UserBase):
    """Schema for creating a new user."""
    password: str


class UserLogin(SQLModel):
    """Schema for user login."""
    email: str
    password: str


class TaskBase(SQLModel):
    """Base model for Task with common fields."""
    title: str = Field(nullable=False, max_length=500)
    description: Optional[str] = Field(default="", max_length=2000)
    completed: bool = Field(default=False)


class Task(TaskBase, table=True):
    """Task entity that belongs to a specific user."""
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to user
    user: Optional[User] = Relationship(back_populates="tasks")


class TaskRead(TaskBase):
    """Schema for reading task data."""
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime


class TaskCreate(TaskBase):
    """Schema for creating a new task."""
    pass


class TaskUpdate(SQLModel):
    """Schema for updating a task."""
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class TaskToggle(SQLModel):
    """Schema for toggling task completion."""
    completed: Optional[bool] = None