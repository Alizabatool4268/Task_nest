"""
Main entry point for the in-memory todo application.
"""
import sys
import os
from typing import List

# Add the src directory to the path to allow relative imports when running from project root
if __name__ == "__main__" and "src" in __file__:
    # When running this file directly from src/, add parent directory to path
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.services.task_manager import TaskManager
from src.cli.commands import CommandHandler


def parse_command(user_input: str) -> tuple[str, List[str]]:
    """
    Parse user input into command and arguments.

    Args:
        user_input: Raw user input string

    Returns:
        Tuple of (command, arguments list)
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []

    command = parts[0].lower()
    args = parts[1:]
    return command, args


def main():
    """
    Main entry point for the todo application.
    """
    print("Welcome to the Enhanced In-Memory Python Todo Application!")
    print("Type 'help' for available commands or 'quit' to exit.")

    # Initialize services
    task_manager = TaskManager()
    command_handler = CommandHandler(task_manager)

    while True:
        try:
            user_input = input("\ntodo> ").strip()

            if not user_input:
                continue

            command, args = parse_command(user_input)

            if command in ['quit', 'exit']:
                print("Goodbye!")
                break
            elif command == 'add':
                result = command_handler.add_command(args)
                print(result)
            elif command in ['list', 'view']:
                result = command_handler.list_command()
                print(result)
            elif command == 'update':
                result = command_handler.update_command(args)
                print(result)
            elif command == 'delete':
                result = command_handler.delete_command(args)
                print(result)
            elif command == 'complete':
                result = command_handler.complete_command(args)
                print(result)
            elif command == 'incomplete':
                result = command_handler.incomplete_command(args)
                print(result)
            elif command == 'help':
                result = command_handler.help_command()
                print(result)
            elif command == 'search':
                result = command_handler.search_command(args)
                print(result)
            elif command == 'filter':
                result = command_handler.filter_command(args)
                print(result)
            elif command == 'sort':
                result = command_handler.sort_command(args)
                print(result)
            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()