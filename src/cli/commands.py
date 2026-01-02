"""
CLI command handlers for the in-memory todo application.
"""
from typing import Optional
from ..services.task_manager import TaskManager


class CommandHandler:
    """
    Handles CLI commands for the todo application.
    """
    def __init__(self, task_manager: TaskManager):
        """
        Initialize the command handler with a TaskManager instance.

        Args:
            task_manager: Instance of TaskManager to handle business logic
        """
        self.task_manager = task_manager

    def add_command(self, args: list) -> str:
        """
        Handle the 'add' command to create a new task.

        Args:
            args: List of arguments [title, description, --priority, --tags]

        Returns:
            String confirmation message
        """
        if len(args) < 1:
            return "Error: Title is required. Usage: add <title> [description] [--priority high|medium|low] [--tags tag1,tag2,...]"

        # Parse arguments for priority and tags
        title = args[0]
        description = None
        priority = "medium"  # default
        tags = None

        i = 1
        while i < len(args):
            arg = args[i]
            if arg == "--priority" and i + 1 < len(args):
                priority = args[i + 1]
                if priority not in ["high", "medium", "low"]:
                    return f"Error: Priority must be one of 'high', 'medium', or 'low', got '{priority}'"
                i += 2  # Skip both --priority and its value
            elif arg == "--tags" and i + 1 < len(args):
                tags_str = args[i + 1]
                tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]
                i += 2  # Skip both --tags and its value
            else:
                # Collect full description until a flag appears
                description_parts = []
                while i < len(args) and not args[i].startswith("--"):
                    description_parts.append(args[i])
                    i += 1
                if description_parts:
                    description = " ".join(description_parts)
            
            # else:
            #     # If we haven't seen any special flags yet, assume the next argument is description
            #     if description is None and not args[i].startswith("--"):
            #         description = args[i]
            #     i += 1

        try:
            task = self.task_manager.add_task(title, description, priority, tags)
            return f"Task added successfully with ID {task.id}: {task.title} (Priority: {task.priority}, Tags: {task.tags})"
        except ValueError as e:
            return f"Error: {str(e)}"

    def list_command(self) -> str:
        """
        Handle the 'list' command to show all tasks.

        Returns:
            String representation of all tasks
        """
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            return "No tasks found."

        result = []
        result.append("All Tasks:")
        for task in tasks:
            status = "X" if task.completed else "O"
            result.append(f"[{status}] ID: {task.id} | Title: {task.title} | Priority: {task.priority}")
            if task.description:
                result.append(f"    Description: {task.description}")
            if task.tags:
                result.append(f"    Tags: {', '.join(task.tags)}")
            if task.due_date:
                result.append(f"    Due: {task.due_date}")
            # Include completion status in the output as specified in the requirements
        return "\n".join(result)
    
    
    def update_command(self, args: list) -> str:
        if len(args) < 1:
            return "Error: Task ID is required. Usage: update <id> [title] [description] [--priority high|medium|low] [--tags tag1,tag2,...]"

        # Validate ID
        try:
            task_id = int(args[0])
        except ValueError:
            return f"Error: Invalid task ID '{args[0]}'. Please provide a valid number."

        # No updates provided
        if len(args) == 1:
            return "Error: Provide at least a title, description, priority, or tags to update."

        # Parse arguments for updates
        title = None
        description = None
        priority = None
        tags = None

        i = 1
        while i < len(args):
            arg = args[i]
            if arg == "--priority" and i + 1 < len(args):
                priority = args[i + 1]
                if priority not in ["high", "medium", "low"]:
                    return f"Error: Priority must be one of 'high', 'medium', or 'low', got '{priority}'"
                i += 2  # Skip both --priority and its value
            elif arg == "--tags" and i + 1 < len(args):
                tags_str = args[i + 1]
                tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]
                i += 2  # Skip both --tags and its value
            else:
                # Title (first plain argument)
                if title is None and not args[i].startswith("--") and args[i] != "_":
                    title = args[i]
                    i += 1
                    continue

                # Description (collect multiple words until a flag)
                if description is None and args[i] != "_":
                    desc_parts = []
                    while i < len(args) and not args[i].startswith("--"):
                        desc_parts.append(args[i])
                        i += 1
                    if desc_parts:
                        description = " ".join(desc_parts)
                    continue

                i += 1

            # else:
            #     # Handle title and description like before
            #     if title is None and args[i] != "_":
            #         title = args[i]
            #     elif description is None and args[i] != "_":
            #         description = " ".join(args[i:]) if args[i] != "_" else None
            #         if description == "None":
            #             description = None
            #         break
            #     i += 1

        # If no updates specified
        if all(v is None for v in [title, description, priority, tags]):
            return "Error: Nothing to update."

        task = self.task_manager.update_task(task_id, title, description, priority, tags)

        if task:
            return f"Task updated successfully: ID {task.id} | Title: {task.title} | Priority: {task.priority}"
        else:
            return f"Error: Task with ID {task_id} not found."


    def delete_command(self, args: list) -> str:
        """
        Handle the 'delete' command to remove a task.

        Args:
            args: List of arguments [id]

        Returns:
            String confirmation message
        """
        if len(args) < 1:
            return "Error: Task ID is required. Usage: delete <id>"

        try:
            task_id = int(args[0])
        except ValueError:
            return f"Error: Invalid task ID '{args[0]}'. Please provide a valid number."

        if self.task_manager.delete_task(task_id):
            return f"Task with ID {task_id} deleted successfully."
        else:
            return f"Error: Task with ID {task_id} not found."

    def complete_command(self, args: list) -> str:
        """
        Handle the 'complete' command to mark a task as complete.

        Args:
            args: List of arguments [id]

        Returns:
            String confirmation message
        """
        if len(args) < 1:
            return "Error: Task ID is required. Usage: complete <id>"

        try:
            task_id = int(args[0])
        except ValueError:
            return f"Error: Invalid task ID '{args[0]}'. Please provide a valid number."

        task = self.task_manager.mark_task_complete(task_id)
        if task:
            return f"Task marked as complete: ID {task.id} | Title: {task.title} | Priority: {task.priority}"
        else:
            return f"Error: Task with ID {task_id} not found."

    def incomplete_command(self, args: list) -> str:
        """
        Handle the 'incomplete' command to mark a task as incomplete.

        Args:
            args: List of arguments [id]

        Returns:
            String confirmation message
        """
        if len(args) < 1:
            return "Error: Task ID is required. Usage: incomplete <id>"

        try:
            task_id = int(args[0])
        except ValueError:
            return f"Error: Invalid task ID '{args[0]}'. Please provide a valid number."

        task = self.task_manager.mark_task_incomplete(task_id)
        if task:
            return f"Task marked as incomplete: ID {task.id} | Title: {task.title} | Priority: {task.priority}"
        else:
            return f"Error: Task with ID {task_id} not found."

    def help_command(self) -> str:
        """
        Handle the 'help' command to show available commands.

        Returns:
            String with help information
        """
        help_text = """
Available commands:
  add <title> [description] [--priority high|medium|low] [--tags tag1,tag2,...]  - Add a new task
  list                         - List all tasks
  update <id> [title] [desc] [--priority high|medium|low] [--tags tag1,tag2,...] - Update a task
  delete <id>                  - Delete a task
  complete <id>                - Mark task as complete
  incomplete <id>              - Mark task as incomplete
  search <keywords>            - Search tasks by keywords
  filter [status|priority|date] - Filter tasks by criteria
  sort [title|priority|date]   - Sort tasks by criteria
  help                         - Show this help message
  quit                         - Exit the application
        """
        return help_text.strip()

    def search_command(self, args: list) -> str:
        """
        Handle the 'search' command to find tasks by keywords.

        Args:
            args: List of arguments [keywords]

        Returns:
            String representation of matching tasks
        """
        if len(args) < 1:
            return "Error: Keywords are required. Usage: search <keywords>"

        keywords = args
        tasks = self.task_manager.search_tasks(keywords)

        if not tasks:
            return "No tasks found matching the search criteria."

        result = []
        result.append(f"Search results for keywords: {', '.join(keywords)}")
        for task in tasks:
            status = "X" if task.completed else "O"
            result.append(f"[{status}] ID: {task.id} | Title: {task.title} | Priority: {task.priority}")
            if task.description:
                result.append(f"    Description: {task.description}")
            if task.tags:
                result.append(f"    Tags: {', '.join(task.tags)}")
            if task.due_date:
                result.append(f"    Due: {task.due_date}")

        return "\n".join(result)

    def filter_command(self, args: list) -> str:
        """
        Handle the 'filter' command to filter tasks by criteria.

        Args:
            args: List of arguments [criteria]

        Returns:
            String representation of filtered tasks
        """
        if len(args) < 1:
            return "Error: Filter criteria are required. Usage: filter [status|priority|date]"

        # Parse filter parameters
        status = None
        priority = None
        due_date = None
        priorities = None

        i = 0
        while i < len(args):
            arg = args[i]
            if arg == "status" and i + 1 < len(args):
                if args[i + 1] in ["completed", "incomplete"]:
                    status = args[i + 1]
                    i += 2
                else:
                    return f"Error: Status must be 'completed' or 'incomplete', got '{args[i + 1]}'"
            elif arg == "priority" and i + 1 < len(args):
                if args[i + 1] in ["high", "medium", "low"]:
                    priority = args[i + 1]
                    i += 2
                else:
                    return f"Error: Priority must be 'high', 'medium', or 'low', got '{args[i + 1]}'"
            elif arg == "date" and i + 1 < len(args):
                # Simple date filter - just check if due_date matches
                due_date = args[i + 1]
                i += 2
            else:
                i += 1

        tasks = self.task_manager.filter_tasks(status=status, priority=priority, due_date=due_date, priorities=priorities)

        if not tasks:
            return "No tasks found matching the filter criteria."

        result = []
        result.append("Filtered tasks:")
        for task in tasks:
            status = "X" if task.completed else "O"
            result.append(f"[{status}] ID: {task.id} | Title: {task.title} | Priority: {task.priority}")
            if task.description:
                result.append(f"    Description: {task.description}")
            if task.tags:
                result.append(f"    Tags: {', '.join(task.tags)}")
            if task.due_date:
                result.append(f"    Due: {task.due_date}")

        return "\n".join(result)

    def sort_command(self, args: list) -> str:
        """
        Handle the 'sort' command to sort tasks by criteria.

        Args:
            args: List of arguments [criteria]

        Returns:
            String representation of sorted tasks
        """
        sort_by = "title"  # default
        ascending = True  # default

        if len(args) >= 1:
            if args[0] in ["title", "priority", "date"]:
                sort_by = args[0]
                if sort_by == "date":
                    sort_by = "due_date"  # match internal field name
            elif args[0] in ["title-asc", "priority-asc", "date-asc"]:
                sort_by = args[0].replace("-asc", "")
                if sort_by == "date":
                    sort_by = "due_date"
                ascending = True
            elif args[0] in ["title-desc", "priority-desc", "date-desc"]:
                sort_by = args[0].replace("-desc", "")
                if sort_by == "date":
                    sort_by = "due_date"
                ascending = False
            else:
                return f"Error: Sort field must be 'title', 'priority', or 'date', got '{args[0]}'"

        # Get all tasks and sort them
        tasks = self.task_manager.get_all_tasks()
        sorted_tasks = self.task_manager.sort_tasks(tasks, sort_by, ascending)

        if not sorted_tasks:
            return "No tasks to sort."

        result = []
        direction = "ascending" if ascending else "descending"
        result.append(f"Tasks sorted by {sort_by} ({direction}):")
        for task in sorted_tasks:
            status = "X" if task.completed else "O"
            result.append(f"[{status}] ID: {task.id} | Title: {task.title} | Priority: {task.priority}")
            if task.description:
                result.append(f"    Description: {task.description}")
            if task.tags:
                result.append(f"    Tags: {', '.join(task.tags)}")
            if task.due_date:
                result.append(f"    Due: {task.due_date}")

        return "\n".join(result)