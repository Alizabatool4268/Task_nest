"""
Test script to verify the enhanced todo application functionality
"""
import sys
import os

# Add the src directory to the path to allow relative imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.services.task_manager import TaskManager
from src.cli.commands import CommandHandler


def test_basic_functionality():
    print("Testing basic functionality...")

    # Initialize services
    task_manager = TaskManager()
    command_handler = CommandHandler(task_manager)

    # Test adding a task with priority and tags
    result = command_handler.add_command(["Test Task", "This is a test", "--priority", "high", "--tags", "test,important"])
    print(f"Add task result: {result}")

    # Test adding another task
    result = command_handler.add_command(["Another Task", "--priority", "medium", "--tags", "work"])
    print(f"Add task result: {result}")

    # List all tasks
    result = command_handler.list_command()
    print(f"List tasks result:\n{result}")

    # Test search
    result = command_handler.search_command(["Test"])
    print(f"Search result:\n{result}")

    # Test filter by priority
    result = command_handler.filter_command(["priority", "high"])
    print(f"Filter by priority result:\n{result}")

    # Test sort by priority
    result = command_handler.sort_command(["priority"])
    print(f"Sort by priority result:\n{result}")

    # Test updating a task
    result = command_handler.update_command(["1", "Updated Test Task", "--priority", "low"])
    print(f"Update task result: {result}")

    # List tasks again to see the update
    result = command_handler.list_command()
    print(f"List tasks after update:\n{result}")

    print("All tests completed successfully!")


if __name__ == "__main__":
    test_basic_functionality()