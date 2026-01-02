# Todo API Contract: In-Memory Python Todo Application (Phase I)

## Operations

### Add Task
- **Command**: `add`
- **Parameters**: title (required), description (optional)
- **Response**: Task object with generated ID
- **Success**: Task added to in-memory storage
- **Error**: Invalid input (empty title)

### Update Task
- **Command**: `update`
- **Parameters**: id (required), title (optional), description (optional)
- **Response**: Updated Task object
- **Success**: Task attributes updated in storage
- **Error**: Task not found, invalid ID

### Delete Task
- **Command**: `delete`
- **Parameters**: id (required)
- **Response**: Confirmation of deletion
- **Success**: Task removed from storage
- **Error**: Task not found, invalid ID

### View Tasks
- **Command**: `list` or `view`
- **Parameters**: None
- **Response**: List of all Task objects
- **Success**: All tasks displayed with details
- **Error**: None (empty list if no tasks)

### Mark Complete/Incomplete
- **Command**: `complete` or `incomplete`
- **Parameters**: id (required), status (required: true/false)
- **Response**: Updated Task object
- **Success**: Task completion status updated
- **Error**: Task not found, invalid ID