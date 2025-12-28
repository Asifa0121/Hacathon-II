"""
Task data model for the Todo App.
Defines the Task entity with required fields and validation.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item that users can manage.

    Attributes:
        id: Unique identifier for the task
        title: Required title of the task
        description: Optional description of the task
        completed: Boolean indicating completion status (default: False)
    """
    id: int
    title: str
    description: Optional[str] = ""
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty or whitespace-only")