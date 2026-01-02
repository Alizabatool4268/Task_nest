---
description: "Task list for In-Memory Python Todo Application (Phase I) implementation"
---

# Tasks: In-Memory Python Todo Application (Phase I)

**Input**: Design documents from `/specs/001-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure with src/ directory
- [x] T002 [P] Create models/, services/, and cli/ subdirectories in src/
- [x] T003 [P] Initialize Python project with pyproject.toml for UV package manager

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/models/task.py based on data-model.md
- [x] T005 [P] Create TodoService in src/services/todo_service.py with in-memory storage dictionary
- [x] T006 [P] Create CLI command handlers skeleton in src/cli/commands.py
- [x] T007 Create main application entry point in src/main.py
- [x] T008 Implement ID generation strategy (incrementing counter) in TodoService

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks with titles and descriptions, and view all existing tasks

**Independent Test**: Can be fully tested by adding a task and then viewing the list of tasks to confirm the task appears correctly.

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement Task class with id, title, description, completed attributes in src/models/task.py
- [x] T010 [P] [US1] Implement add_task method in TodoService to store tasks in dictionary
- [x] T011 [US1] Implement get_all_tasks method in TodoService to return all tasks
- [x] T012 [US1] Implement add command handler in src/cli/commands.py
- [x] T013 [US1] Implement list command handler in src/cli/commands.py
- [x] T014 [US1] Connect add command to TodoService add_task functionality
- [x] T015 [US1] Connect list command to TodoService get_all_tasks functionality
- [x] T016 [US1] Add validation for task title (not empty) in add_task method
- [x] T017 [US1] Format task output for console display in list command

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Allow users to modify existing tasks or remove them from the system

**Independent Test**: Can be fully tested by creating a task, updating its details, and verifying the changes are reflected in the system.

### Implementation for User Story 2

- [x] T018 [P] [US2] Implement update_task method in TodoService to modify existing tasks
- [x] T019 [P] [US2] Implement delete_task method in TodoService to remove tasks from storage
- [x] T020 [US2] Implement update command handler in src/cli/commands.py
- [x] T021 [US2] Implement delete command handler in src/cli/commands.py
- [x] T022 [US2] Connect update command to TodoService update_task functionality
- [x] T023 [US2] Connect delete command to TodoService delete_task functionality
- [x] T024 [US2] Add validation for task existence in update and delete operations
- [x] T025 [US2] Add error handling for invalid task IDs

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P3)

**Goal**: Allow users to track the completion status of tasks

**Independent Test**: Can be fully tested by creating a task, marking it complete, and verifying the status change is reflected when viewing the task.

### Implementation for User Story 3

- [x] T026 [P] [US3] Implement mark_task_complete method in TodoService to update completion status
- [x] T027 [P] [US3] Implement mark_task_incomplete method in TodoService to update completion status
- [x] T028 [US3] Implement complete command handler in src/cli/commands.py
- [x] T029 [US3] Implement incomplete command handler in src/cli/commands.py
- [x] T030 [US3] Connect complete command to TodoService mark_task_complete functionality
- [x] T031 [US3] Connect incomplete command to TodoService mark_task_incomplete functionality
- [x] T032 [US3] Add validation for task existence in completion operations
- [x] T033 [US3] Add toggle completion method in TodoService for flexible status changes

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T034 [P] Add comprehensive error handling across all CLI commands
- [x] T035 [P] Add input validation for all command parameters
- [x] T036 Add help command to display available commands and usage
- [x] T037 Implement command parsing and routing in main.py
- [x] T038 Add proper console output formatting for all operations
- [x] T039 [P] Add edge case handling (empty inputs, invalid IDs, etc.)
- [x] T040 Run quickstart.md validation checklist
- [x] T041 Add basic documentation comments to all functions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement Task class with id, title, description, completed attributes in src/models/task.py"
Task: "Implement add_task method in TodoService to store tasks in dictionary"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence