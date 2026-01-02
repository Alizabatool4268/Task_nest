"""
Task data model for the in-memory todo application.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a todo item with title, description, completion status, and unique identifier.

    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required)
        description: Description of the task (optional)
        completed: Completion status of the task (default is False)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the task attributes after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if not isinstance(self.title, str):
            raise TypeError("Task title must be a string")
        if self.description is not None and not isinstance(self.description, str):
            raise TypeError("Task description must be a string")
        if not isinstance(self.completed, bool):
            raise TypeError("Task completion status must be a boolean")