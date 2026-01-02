"""
CLI command handlers for the in-memory todo application.
"""
from typing import Optional
from ..services.todo_service import TodoService


class CommandHandler:
    """
    Handles CLI commands for the todo application.
    """
    def __init__(self, todo_service: TodoService):
        """
        Initialize the command handler with a TodoService instance.

        Args:
            todo_service: Instance of TodoService to handle business logic
        """
        self.todo_service = todo_service

    def add_command(self, args: list) -> str:
        """
        Handle the 'add' command to create a new task.

        Args:
            args: List of arguments [title, description]

        Returns:
            String confirmation message
        """
        if len(args) < 1:
            return "Error: Title is required. Usage: add <title> [description]"

        title = args[0]
        description = " ".join(args[1:]) if len(args) > 1 else None

        try:
            task = self.todo_service.add_task(title, description)
            return f"Task added successfully with ID {task.id}: {task.title}"
        except ValueError as e:
            return f"Error: {str(e)}"

    def list_command(self) -> str:
        """
        Handle the 'list' command to show all tasks.

        Returns:
            String representation of all tasks
        """
        tasks = self.todo_service.get_all_tasks()
        if not tasks:
            return "No tasks found."

        result = []
        result.append("All Tasks:")
        for task in tasks:
            status = "X" if task.completed else "O"
            result.append(f"[{status}] ID: {task.id} | Title: {task.title}")
            if task.description:
                result.append(f"    Description: {task.description}")
            # Include completion status in the output as specified in the requirements
        return "\n".join(result)
    
    
    def update_command(self, args: list) -> str:
        if len(args) < 1:
            return "Error: Task ID is required. Usage: update <id> [title] [description]"

        # Validate ID
        try:
            task_id = int(args[0])
        except ValueError:
            return f"Error: Invalid task ID '{args[0]}'. Please provide a valid number."

        # No updates provided
        if len(args) == 1:
            return "Error: Provide at least a title or a description to update."

        # Title (second argument)
        title = args[1] if len(args) > 1 and args[1] != "_" else None

        # Description (everything after title)
        if len(args) > 2:
            if args[2] == "_":
                description = None
            else:
                description = " ".join(args[2:])
        else:
            description = None

        # If both skipped
        if title is None and description is None:
            return "Error: Nothing to update."

        task = self.todo_service.update_task(task_id, title, description)

        if task:
            return f"Task updated successfully: ID {task.id} | Title: {task.title}"
        else:
            return f"Error: Task with ID {task_id} not found."

    # def update_command(self, args: list) -> str:
    #     """
    #     Handle the 'update' command to modify an existing task.

    #     Args:
    #         args: List of arguments [id, title, description]

    #     Returns:
    #         String confirmation message
    #     """
    #     if len(args) < 1:
    #         return "Error: Task ID is required. Usage: update <id> [title] [description]"

    #     try:
    #         task_id = int(args[0])
    #     except ValueError:
    #         return f"Error: Invalid task ID '{args[0]}'. Please provide a valid number."

    #     # Extract title and description from args (skip the ID at index 0)
    #     title = args[1] if len(args) > 1 and args[1] != '_' else None
    #     description = args[2] if len(args) > 2 and args[2] != '_' else None

    #     # If both are '_', it means we don't want to update those fields
    #     if title == '_' and description == '_':
    #         title = None
    #         description = None
    #     elif title == '_':
    #         title = None
    #     elif description == '_':
    #         description = None

    #     task = self.todo_service.update_task(task_id, title, description)
    #     if task:
    #         return f"Task updated successfully: ID {task.id} | Title: {task.title}"
    #     else:
    #         return f"Error: Task with ID {task_id} not found."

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

        if self.todo_service.delete_task(task_id):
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

        task = self.todo_service.mark_task_complete(task_id)
        if task:
            return f"Task marked as complete: ID {task.id} | Title: {task.title}"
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

        task = self.todo_service.mark_task_incomplete(task_id)
        if task:
            return f"Task marked as incomplete: ID {task.id} | Title: {task.title}"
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
  add <title> [description]    - Add a new task
  list                         - List all tasks
  update <id> [title] [desc]   - Update a task (use '_' to skip a field)
  delete <id>                  - Delete a task
  complete <id>                - Mark task as complete
  incomplete <id>              - Mark task as incomplete
  help                         - Show this help message
  quit                         - Exit the application
        """
        return help_text.strip()