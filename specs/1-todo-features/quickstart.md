# Quickstart Guide: Intermediate Features Upgrade Todo Application

**Feature**: 1-todo-features
**Date**: 2026-01-02
**Status**: Complete

## Overview

This guide explains how to implement and use the enhanced Todo application with priorities, tags, search, filtering, and sorting features.

## Prerequisites

- Python 3.8 or higher
- No additional dependencies required
- Existing basic Todo application codebase

## Implementation Steps

### 1. Extend Task Model

Update the Task class to include new fields:

```python
class Task:
    def __init__(self, id, title, description="", completed=False, priority="medium", tags=None, due_date=""):
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.priority = priority  # "high", "medium", or "low"
        self.tags = tags if tags is not None else []  # List of strings
        self.due_date = due_date  # Optional date string
```

### 2. Implement Task Manager

Create or update the TaskManager class with new functionality:

- Search methods: keyword search across title, description, and tags
- Filter methods: status, priority, and date-based filtering
- Sort methods: alphabetical, priority, and due date sorting
- Tag management: add, remove, and update tags

### 3. Update CLI Interface

Add new command options:
- `--priority`: Set task priority
- `--tags`: Add tags to tasks
- `--search`: Search for tasks
- `--filter`: Filter tasks by criteria
- `--sort`: Sort tasks by specified criteria

### 4. Maintain Backward Compatibility

Ensure existing commands continue to work:
- `add` command still works without priority/tags
- `list`, `complete`, `delete` commands remain functional
- Default values maintain existing behavior

## New Features

### Priorities
- Tasks can be assigned "high", "medium", or "low" priority
- Default priority is "medium" for new tasks
- Priority affects sorting order (high first)

### Tags
- Tasks can have multiple tags
- Tags are stored as a list of strings
- Tags can be searched and filtered

### Search
- Search across title, description, and tags
- Case-insensitive matching
- Multiple keywords supported

### Filtering
- Filter by completion status
- Filter by priority levels
- Filter by due date ranges
- Multiple filters can be combined

### Sorting
- Sort by title (alphabetical)
- Sort by priority (high to low)
- Sort by due date (earliest first)
- Sorting applies to filtered/searched results

## Usage Examples

### Creating Tasks with Priority and Tags
```
add "Important task" --priority high --tags work,urgent
```

### Searching Tasks
```
list --search "important"
```

### Filtering Tasks
```
list --filter priority:high --filter status:incomplete
```

### Sorting Tasks
```
list --sort priority
```

### Combined Operations
```
list --search "work" --filter priority:high --sort due_date
```

## Validation and Error Handling

- Invalid priority values are rejected with helpful messages
- Duplicate tags are automatically handled
- Invalid date formats are validated
- Required fields are enforced

## Testing the Implementation

1. Create tasks with various priorities and tags
2. Verify search returns correct results
3. Test filtering combinations
4. Confirm sorting works as expected
5. Ensure backward compatibility with existing commands