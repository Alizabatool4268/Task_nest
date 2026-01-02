# Data Model: Intermediate Features Upgrade Todo Application

**Feature**: 1-todo-features
**Date**: 2026-01-02
**Status**: Complete

## Task Entity

### Fields
- **id**: `int` - Unique identifier for the task (auto-incremented)
- **title**: `str` - Task title/description (required)
- **description**: `str` - Detailed task description (optional, default: "")
- **completed**: `bool` - Task completion status (default: False)
- **priority**: `str` - Task priority level (values: "high", "medium", "low"; default: "medium")
- **tags**: `list[str]` - List of tags associated with the task (default: [])
- **due_date**: `str` - Optional due date in ISO format (YYYY-MM-DD, default: "")

### Validation Rules
- **id**: Must be unique positive integer
- **title**: Required, non-empty string
- **priority**: Must be one of "high", "medium", "low"
- **tags**: List of strings, no duplicates allowed
- **due_date**: If provided, must be in valid date format

### State Transitions
- **Creation**: New task with default values (medium priority, empty tags, incomplete status)
- **Update**: Modify any field except id
- **Completion**: Change completed status from False to True
- **Reversion**: Change completed status from True to False

## Search Query Entity

### Fields
- **keywords**: `list[str]` - List of keywords to search for
- **case_sensitive**: `bool` - Whether search should be case-sensitive (default: False)

### Validation Rules
- **keywords**: Must contain at least one non-empty keyword

## Filter Criteria Entity

### Fields
- **status**: `str or None` - Filter by completion status ("completed", "incomplete", None for all)
- **priorities**: `list[str]` - Filter by priority levels (subset of ["high", "medium", "low"])
- **due_date_from**: `str or None` - Filter tasks with due date on or after this date
- **due_date_to**: `str or None` - Filter tasks with due date on or before this date

### Validation Rules
- **status**: Must be one of "completed", "incomplete", or None
- **priorities**: All values must be from ["high", "medium", "low"]
- **due_date_from/due_date_to**: If provided, must be in valid date format

## Sort Criteria Entity

### Fields
- **sort_by**: `str` - Sorting method ("title", "priority", "due_date", "status")
- **ascending**: `bool` - Sort order (True for ascending, False for descending)

### Validation Rules
- **sort_by**: Must be one of the allowed sorting methods

## Relationships

### Task Composition
- Each Task contains a collection of tags (0 to many)
- Each Task has a single priority value
- Each Task has a single due date (optional)

## Data Access Patterns

### Common Queries
1. **All tasks**: Retrieve all tasks with default ordering
2. **Filtered tasks**: Retrieve tasks matching specific filter criteria
3. **Search results**: Retrieve tasks matching search keywords
4. **Sorted tasks**: Retrieve tasks ordered by specified criteria

### Indexing Strategy
- Primary index on `id` for fast lookups
- No additional indexes needed for in-memory implementation with reasonable task counts

## Backward Compatibility
- Existing tasks without priority/tags maintain their original behavior
- New fields are optional for backward compatibility
- Default values ensure existing functionality remains intact