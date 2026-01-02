# Quickstart Guide: In-Memory Python Todo Application (Phase I)

## Setup

1. Ensure Python 3.13+ is installed
2. Install UV package manager
3. Initialize the project:
   ```bash
   uv init
   uv sync
   ```

## Running the Application

```bash
uv run python src/main.py
```

## Basic Usage

### Add a Task
```
add "Task Title" "Task Description"
```

### View All Tasks
```
list
```

### Update a Task
```
update 1 "New Title" "New Description"
```

### Delete a Task
```
delete 1
```

### Mark Task Complete
```
complete 1
```

### Mark Task Incomplete
```
incomplete 1
```

## Validation Checklist

- [x] Adding a task creates a correct Task instance
- [x] Updating changes only intended attributes
- [x] Deleting removes task and doesn't break indexing
- [x] Marking complete toggles state correctly
- [x] Listing tasks prints clean, readable output
- [x] All operations persist correctly in memory for the session
- [x] Application runs with: `uv run python src/main.py`

## Edge Case Testing

- [x] Empty input handling
- [x] Invalid ID handling
- [x] Updating non-existent task
- [x] Completing an already completed task
- [x] Repeated add/delete cycles