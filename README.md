# Enhanced In-Memory Python Todo Application

This is an enhanced version of the in-memory todo application with additional features for better task organization and management.

## Features

- **Task Management**: Add, update, delete, complete, and list tasks
- **Priority Levels**: Assign high, medium, or low priority to tasks
- **Tags**: Add tags to tasks for better categorization
- **Search**: Search tasks by keywords in title, description, and tags
- **Filter**: Filter tasks by status, priority, and due date
- **Sort**: Sort tasks by title, priority, or due date
- **Due Dates**: Optional due dates for tasks

## Installation

The application is written in Python and requires Python 3.8+ to run. No external dependencies are required.

## Usage

Run the application using:

```bash
python src/main.py
```

The application will start in interactive mode. Type `help` to see available commands.

### Available Commands

- `add <title> [description] [--priority high|medium|low] [--tags tag1,tag2,...]` - Add a new task
- `list` - List all tasks
- `update <id> [title] [desc] [--priority high|medium|low] [--tags tag1,tag2,...]` - Update a task
- `delete <id>` - Delete a task
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `search <keywords>` - Search tasks by keywords
- `filter [status|priority|date]` - Filter tasks by criteria
- `sort [title|priority|date]` - Sort tasks by criteria
- `help` - Show help message
- `quit` - Exit the application

### Examples

```bash
# Add a task with priority and tags
add "Complete project" "Finish the project by Friday" --priority high --tags work,urgent

# List all tasks
list

# Search for tasks containing "project"
search project

# Filter tasks by priority
filter priority high

# Sort tasks by priority
sort priority
```

## Architecture

The application follows a modular architecture:

- `src/models/task.py` - Task data model with priority, tags, and due date fields
- `src/services/task_manager.py` - Business logic for task management with search, filter, and sort capabilities
- `src/lib/utils.py` - Utility functions for priority comparison, tag management, and search operations
- `src/cli/commands.py` - CLI command handlers
- `src/main.py` - Main application entry point

## Backward Compatibility

The application maintains full backward compatibility with the original todo application. All existing commands continue to work as before, with new features being optional enhancements.

## Data Model

Each task contains the following fields:
- `id`: Unique identifier
- `title`: Task title
- `description`: Optional task description
- `completed`: Boolean indicating completion status
- `priority`: Priority level (high, medium, low)
- `tags`: List of tags associated with the task
- `due_date`: Optional due date in YYYY-MM-DD format
