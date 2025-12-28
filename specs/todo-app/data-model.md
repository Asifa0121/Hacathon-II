# Data Model: Todo App

## Task Entity

**Definition**: Represents a single todo item that users can manage

**Fields**:
- `id`: int (unique identifier, auto-assigned)
- `title`: str (required, non-empty)
- `description`: str (optional, can be empty)
- `completed`: bool (default: False)

**Validation Rules**:
- `id` must be unique within the application
- `title` must be provided and not empty/whitespace-only
- `completed` is boolean (True=complete, False=incomplete)

**State Transitions**:
- New task: `completed = False` (default)
- Toggle operation: `completed = not completed`

## In-Memory Storage

**Structure**: List of Task objects in application memory

**Operations**:
- Add: Append new Task to list
- Read: Iterate through list to view tasks
- Update: Find Task by ID, modify fields
- Delete: Remove Task from list by ID
- Toggle: Find Task by ID, flip completed status

**Constraints**:
- No persistence outside application runtime
- All data lost when application terminates
- Unique ID enforcement within session