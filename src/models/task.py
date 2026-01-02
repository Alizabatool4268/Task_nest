"""
Task data model for the in-memory todo application.
"""
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Task:
    """
    Represents a todo item with title, description, completion status, priority, tags, and due date.

    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required)
        description: Description of the task (optional)
        completed: Completion status of the task (default is False)
        priority: Priority level of the task (default is "medium")
        tags: List of tags associated with the task (default is empty list)
        due_date: Due date of the task in YYYY-MM-DD format (optional)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: str = "medium"
    tags: List[str] = None
    due_date: Optional[str] = None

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

        # Validate priority
        if self.priority not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of 'high', 'medium', or 'low', got '{self.priority}'")

        # Initialize tags as empty list if not provided
        if self.tags is None:
            self.tags = []

        # Validate tags
        if not isinstance(self.tags, list):
            raise TypeError("Task tags must be a list")
        for tag in self.tags:
            if not isinstance(tag, str):
                raise TypeError("Each tag must be a string")

        # Validate due date format if provided
        if self.due_date is not None:
            self._validate_date_format(self.due_date)

    def _validate_date_format(self, date_str: str):
        """Validate that the date string is in YYYY-MM-DD format."""
        import re
        pattern = r"^\d{4}-\d{2}-\d{2}$"
        if not re.match(pattern, date_str):
            raise ValueError(f"Due date must be in YYYY-MM-DD format, got '{date_str}'")