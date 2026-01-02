"""
TaskManager for the enhanced todo application.
Implements business logic for CRUD operations, search, filtering, and sorting of tasks.
"""
from typing import Dict, List, Optional, Any
from ..models.task import Task
from ..lib.utils import priority_to_int, normalize_tags, validate_date_format, keyword_search, parse_filter_params
from datetime import datetime


class TaskManager:
    """
    Business logic for CRUD operations, search, filtering, and sorting of tasks.
    Uses in-memory dictionary storage for O(1) lookup performance.
    """
    def __init__(self):
        """Initialize the manager with empty task storage and ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: Optional[str] = None, priority: str = "medium",
                 tags: Optional[List[str]] = None, due_date: Optional[str] = None) -> Task:
        """
        Add a new task to the system with enhanced fields.

        Args:
            title: Title of the task (required)
            description: Description of the task (optional)
            priority: Priority level of the task (high, medium, low; default: medium)
            tags: List of tags for the task (optional)
            due_date: Due date in YYYY-MM-DD format (optional)

        Returns:
            The newly created Task object with assigned ID

        Raises:
            ValueError: If title is empty or priority is invalid
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        # Validate priority
        if priority not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of 'high', 'medium', or 'low', got '{priority}'")

        # Validate due date if provided
        if due_date and not validate_date_format(due_date):
            raise ValueError(f"Due date must be in YYYY-MM-DD format, got '{due_date}'")

        task_id = self._next_id
        self._next_id += 1

        # Normalize tags if provided
        normalized_tags = normalize_tags(tags) if tags else []

        task = Task(
            id=task_id,
            title=title,
            description=description,
            completed=False,
            priority=priority,
            tags=normalized_tags,
            due_date=due_date
        )
        self._tasks[task_id] = task
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the system.

        Returns:
            List of all Task objects
        """
        return list(self._tasks.values())

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                    priority: Optional[str] = None, tags: Optional[List[str]] = None,
                    due_date: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task's fields.

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)
            priority: New priority (optional)
            tags: New tags (optional)
            due_date: New due date (optional)

        Returns:
            Updated Task object if successful, None if task doesn't exist
        """
        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if priority is not None:
            if priority in ["high", "medium", "low"]:
                task.priority = priority
        if tags is not None:
            task.tags = normalize_tags(tags)
        if due_date is not None:
            if due_date == "" or validate_date_format(due_date):
                task.due_date = due_date

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the system.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if task didn't exist
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        return True

    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as complete.

        Args:
            task_id: ID of the task to mark complete

        Returns:
            Updated Task object if successful, None if task doesn't exist
        """
        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]
        task.completed = True
        return task

    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as incomplete.

        Args:
            task_id: ID of the task to mark incomplete

        Returns:
            Updated Task object if successful, None if task doesn't exist
        """
        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]
        task.completed = False
        return task

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            Updated Task object if successful, None if task doesn't exist
        """
        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]
        task.completed = not task.completed
        return task

    def search_tasks(self, keywords: List[str], case_sensitive: bool = False) -> List[Task]:
        """
        Search tasks by keywords in title, description, and tags.

        Args:
            keywords: List of keywords to search for
            case_sensitive: Whether the search should be case sensitive

        Returns:
            List of tasks that match the search criteria
        """
        if not keywords:
            return []

        results = []
        for task in self._tasks.values():
            # Check title
            if keyword_search(task.title, keywords, case_sensitive):
                results.append(task)
                continue

            # Check description
            if task.description and keyword_search(task.description, keywords, case_sensitive):
                results.append(task)
                continue

            # Check tags
            for tag in task.tags:
                if keyword_search(tag, keywords, case_sensitive):
                    results.append(task)
                    break

        return results

    def filter_tasks(self, status: Optional[str] = None, priority: Optional[str] = None,
                     due_date: Optional[str] = None, priorities: Optional[List[str]] = None) -> List[Task]:
        """
        Filter tasks by various criteria.

        Args:
            status: Filter by completion status ("completed", "incomplete")
            priority: Filter by single priority level
            due_date: Filter by specific due date
            priorities: Filter by multiple priority levels

        Returns:
            List of tasks that match the filter criteria
        """
        results = []

        for task in self._tasks.values():
            # Check status filter
            if status:
                if status == "completed" and not task.completed:
                    continue
                elif status == "incomplete" and task.completed:
                    continue

            # Check single priority filter
            if priority:
                if task.priority != priority:
                    continue

            # Check multiple priorities filter
            if priorities:
                if task.priority not in priorities:
                    continue

            # Check due date filter
            if due_date:
                if task.due_date != due_date:
                    continue

            results.append(task)

        return results

    def sort_tasks(self, tasks: List[Task], sort_by: str = "title", ascending: bool = True) -> List[Task]:
        """
        Sort tasks by various criteria.

        Args:
            tasks: List of tasks to sort
            sort_by: Field to sort by ("title", "priority", "due_date", "status")
            ascending: Sort order (True for ascending, False for descending)

        Returns:
            List of tasks sorted by the specified criteria
        """
        if not tasks:
            return tasks

        def sort_key(task):
            if sort_by == "title":
                return task.title.lower()
            elif sort_by == "priority":
                return priority_to_int(task.priority)
            elif sort_by == "due_date":
                if task.due_date:
                    try:
                        return datetime.strptime(task.due_date, "%Y-%m-%d")
                    except ValueError:
                        # If date is invalid, treat as far future
                        return datetime.max
                else:
                    # If no due date, treat as far future
                    return datetime.max
            elif sort_by == "status":
                # Completed tasks last
                return task.completed
            else:
                # Default to title
                return task.title.lower()

        return sorted(tasks, key=sort_key, reverse=not ascending)

    def query_tasks(self, search_keywords: Optional[List[str]] = None, case_sensitive: bool = False,
                    status: Optional[str] = None, priority: Optional[str] = None,
                    due_date: Optional[str] = None, priorities: Optional[List[str]] = None,
                    sort_by: str = "title", ascending: bool = True) -> List[Task]:
        """
        Query tasks with search, filter, and sort capabilities.

        Args:
            search_keywords: Keywords to search for
            case_sensitive: Whether search should be case sensitive
            status: Filter by status
            priority: Filter by single priority
            due_date: Filter by specific due date
            priorities: Filter by multiple priorities
            sort_by: Field to sort by
            ascending: Sort order

        Returns:
            List of tasks matching all criteria, sorted as specified
        """
        # Start with all tasks
        tasks = list(self._tasks.values())

        # Apply search if provided
        if search_keywords:
            tasks = self.search_tasks(search_keywords, case_sensitive)

        # Apply filters
        filtered_tasks = []
        for task in tasks:
            # Check status filter
            if status:
                if status == "completed" and not task.completed:
                    continue
                elif status == "incomplete" and task.completed:
                    continue

            # Check single priority filter
            if priority:
                if task.priority != priority:
                    continue

            # Check multiple priorities filter
            if priorities:
                if task.priority not in priorities:
                    continue

            # Check due date filter
            if due_date:
                if task.due_date != due_date:
                    continue

            filtered_tasks.append(task)

        # Apply sorting
        sorted_tasks = self.sort_tasks(filtered_tasks, sort_by, ascending)

        return sorted_tasks