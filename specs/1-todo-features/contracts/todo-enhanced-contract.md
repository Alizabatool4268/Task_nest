# API Contracts: Todo Application Enhanced Features

**Feature**: 1-todo-features
**Date**: 2026-01-02
**Status**: Draft

## Overview

This document defines the API contracts for the enhanced Todo application features.

## Task Entity Contract

### Task Object Structure
```
{
  "id": integer,
  "title": string,
  "description": string,
  "completed": boolean,
  "priority": "high" | "medium" | "low",
  "tags": [string],
  "due_date": string (optional, ISO format: YYYY-MM-DD)
}
```

### Priority Values
- `"high"`: Highest priority tasks
- `"medium"`: Default priority level
- `"low"`: Lowest priority tasks

### Tag Constraints
- Tags must be non-empty strings
- Duplicate tags for a single task should be ignored
- Maximum 10 tags per task (implementation detail)

## CLI Command Contracts

### Add Task Command
```
add <title> [--description DESC] [--priority LEVEL] [--tags TAG1,TAG2,...] [--due-date YYYY-MM-DD]
```

**Response**: Task object with assigned ID

### List Tasks Command
```
list [--search KEYWORDS] [--filter FILTER_EXPR] [--sort SORT_EXPR]
```

**Response**: Array of Task objects

### Filter Expression Format
- `status:completed` or `status:incomplete`
- `priority:high`, `priority:medium`, or `priority:low`
- `due_date:YYYY-MM-DD` or date ranges

### Sort Expression Format
- `title` (alphabetical)
- `priority` (high to low)
- `due_date` (earliest to latest)
- `status` (incomplete first)

## Search Contract

### Search Behavior
- Case-insensitive matching
- Searches across title, description, and tags
- Multiple keywords treated as AND operation
- Returns all matching tasks

## Validation Contracts

### Input Validation
- Title is required and non-empty
- Priority must be one of specified values
- Tags must be valid strings
- Dates must be in ISO format

### Error Responses
- Invalid input: Returns descriptive error message
- Unknown command: Returns list of valid commands