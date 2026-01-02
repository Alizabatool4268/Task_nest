# Data Model: In-Memory Python Todo Application (Phase I)

## Entity: Task

**Attributes**:
- `id` (int): Unique identifier for the task, generated using incrementing counter
- `title` (str): Title of the task, required field
- `description` (str): Description of the task, optional field
- `completed` (bool): Completion status of the task, default is False

**Validation Rules**:
- `id` must be unique within the system
- `title` must not be empty or None
- `title` and `description` must be strings
- `completed` must be a boolean value

**State Transitions**:
- `incomplete` → `completed`: When user marks task as complete
- `completed` → `incomplete`: When user marks task as incomplete

**Relationships**:
- None (standalone entity for Phase I)

## Data Storage Structure

**In-Memory Storage**:
- Python dictionary with structure: `{id: Task_object}`
- Provides O(1) lookup, insertion, and deletion performance
- Dictionary maintained in TodoService instance for the session duration
- Data is lost when application session ends (as required by constraints)