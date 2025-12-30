# Data Model: CLI Todo Application

**Feature**: CLI Todo Application
**Branch**: 001-todo-cli-app
**Date**: 2025-12-30
**Phase**: 1 - Design

## Overview

This document defines the data structures and their relationships for the CLI Todo application. All data is stored in-memory and follows the Task model defined in the constitution.

## Entities

### Task

**Purpose**: Represents a single todo item with metadata about its state and content.

**Attributes**:

| Attribute | Type | Required | Default | Constraints | Description |
|-----------|------|----------|---------|-------------|-------------|
| `id` | `int` | Yes | Auto-generated | Positive integer, unique, auto-incrementing | Unique identifier for the task |
| `title` | `str` | Yes | None | Non-empty, no whitespace-only | Brief description of the task |
| `description` | `str` | Yes | None | Non-empty, no whitespace-only | Detailed information about the task |
| `completed` | `bool` | No | `False` | Boolean only | Whether the task is completed |

**Validation Rules**:
- `id`: Must be positive integer (>= 1), automatically assigned, immutable after creation
- `title`: Must not be empty or whitespace-only after `.strip()`
- `description`: Must not be empty or whitespace-only after `.strip()`
- `completed`: Boolean only (`True` or `False`)

**State Transitions**:
```
[Created] ─────────────────> [Incomplete] ◄──┐
               │                    │         │
               │                    │         │
               │                    ▼         │
               │              [Completed] ────┘
               │
               ▼
          [Deleted]
```

**State Descriptions**:
- **Created**: Task object instantiated with auto-generated ID
- **Incomplete**: Task exists with `completed=False` (default state)
- **Completed**: Task exists with `completed=True`
- **Deleted**: Task removed from storage (no longer exists)

**Python Implementation**:
```python
from dataclasses import dataclass

@dataclass
class Task:
    """
    Represents a todo task with unique identifier and completion status.

    Attributes:
        id: Unique positive integer identifier (auto-generated)
        title: Task title (non-empty string)
        description: Detailed task description (non-empty string)
        completed: Whether task is complete (default: False)
    """
    id: int
    title: str
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate task attributes after initialization."""
        if self.id < 1:
            raise ValueError("Task ID must be positive integer")
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty or whitespace")
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty or whitespace")
```

---

### TaskManager State

**Purpose**: Manages the collection of tasks and tracks the next available ID.

**Attributes**:

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `tasks` | `list[Task]` | Yes | `[]` | In-memory list of all tasks |
| `next_id` | `int` | Yes | `1` | Counter for generating unique IDs |

**Invariants**:
- `tasks` list maintains insertion order
- `next_id` always greater than any existing task ID
- `next_id` only increments, never decrements
- No duplicate IDs in `tasks` list
- All tasks in list have valid attributes

**Operations**:
- Add task: Append to list, increment `next_id`
- Delete task: Remove from list, do not decrement `next_id`
- Update task: Modify task in-place in list
- Find task: Linear search by ID through list
- List tasks: Return entire list (no modification)

**Python Implementation**:
```python
class TaskManagerAgent:
    """
    Manages in-memory task storage and CRUD operations.

    Attributes:
        tasks: List of all Task objects
        next_id: Counter for generating unique task IDs
    """
    def __init__(self):
        self.tasks: list[Task] = []
        self.next_id: int = 1
```

---

## Relationships

### Task ↔ TaskManager

**Relationship Type**: Composition (TaskManager owns Tasks)

**Cardinality**: One TaskManager to Many Tasks (1:N)

**Lifecycle**:
- Task created by TaskManager with auto-generated ID
- Task stored in TaskManager's list
- Task deleted from list but ID never reused
- Task cannot exist independently of TaskManager

**Diagram**:
```
┌─────────────────────────┐
│   TaskManagerAgent      │
│                         │
│  - tasks: list[Task]    │◄──────┐
│  - next_id: int         │       │ composition
└─────────────────────────┘       │ (owns)
                                  │
                          ┌───────▼──────┐
                          │     Task     │
                          │              │
                          │  - id        │
                          │  - title     │
                          │  - description│
                          │  - completed │
                          └──────────────┘
                                 *
                          (many instances)
```

---

## Data Flow

### Add Task Flow

```
User Input (title, description)
    │
    ▼
ValidationAgent.validate_title(title)
ValidationAgent.validate_description(description)
    │
    ▼
TaskManagerAgent.add_task(title, description)
    │
    ├─> Create Task(id=next_id, title, description, completed=False)
    ├─> Append task to tasks list
    ├─> Increment next_id
    │
    ▼
Return new Task to CLI
```

### Update Task Flow

```
User Input (id, new_title?, new_description?)
    │
    ▼
ValidationAgent.validate_id(id)
ValidationAgent.validate_title(new_title) if provided
ValidationAgent.validate_description(new_description) if provided
    │
    ▼
TaskManagerAgent.update_task(id, new_title?, new_description?)
    │
    ├─> Find task by id in tasks list
    ├─> Update task.title if new_title provided
    ├─> Update task.description if new_description provided
    │
    ▼
Return updated Task to CLI
```

### Toggle Complete Flow

```
User Input (id)
    │
    ▼
ValidationAgent.validate_id(id)
    │
    ▼
TaskManagerAgent.toggle_complete(id)
    │
    ├─> Find task by id in tasks list
    ├─> Set task.completed = not task.completed
    │
    ▼
Return updated Task to CLI
```

### Delete Task Flow

```
User Input (id)
    │
    ▼
ValidationAgent.validate_id(id)
    │
    ▼
TaskManagerAgent.delete_task(id)
    │
    ├─> Find task by id in tasks list
    ├─> Remove task from list
    ├─> (next_id remains unchanged)
    │
    ▼
Return success confirmation to CLI
```

### View Tasks Flow

```
User Input (view command)
    │
    ▼
TaskManagerAgent.get_all_tasks()
    │
    ├─> Return copy of tasks list
    │
    ▼
ListFormattingSkill.format_tasks(tasks)
    │
    ├─> Format each task with ID, status, title, description
    ├─> Use [✓] for completed, [ ] for incomplete
    │
    ▼
Display formatted output to user
```

---

## Storage Constraints

### In-Memory Limitations

**Phase I Constraints**:
- All data lost when application exits
- No persistence between sessions
- Maximum tasks limited by available RAM
- Single application instance (no shared state)

**Practical Limits**:
- Expected usage: < 100 tasks per session
- Memory per task: ~100-500 bytes (depending on title/description length)
- Total memory for 100 tasks: < 50 KB (negligible)

### Future Considerations (Out of Scope for Phase I)

**Not Implemented**:
- File persistence (JSON, SQLite)
- Database storage (PostgreSQL, MongoDB)
- Cloud synchronization
- Multi-user access
- Transaction management
- Data backup/recovery

**Deferred to Future Phases**:
- Phase II: File-based persistence
- Phase III: Database integration
- Phase IV: Cloud sync and multi-user

---

## Validation Rules Reference

### Title Validation

```python
def validate_title(title: str) -> tuple[bool, str]:
    """
    Validate task title.

    Rules:
    - Must not be None
    - Must not be empty string
    - Must not be whitespace-only

    Returns:
        (is_valid, error_message)
    """
    if title is None:
        return False, "Title cannot be None"
    if not title.strip():
        return False, "Title cannot be empty or whitespace"
    return True, ""
```

### Description Validation

```python
def validate_description(description: str) -> tuple[bool, str]:
    """
    Validate task description.

    Rules:
    - Must not be None
    - Must not be empty string
    - Must not be whitespace-only

    Returns:
        (is_valid, error_message)
    """
    if description is None:
        return False, "Description cannot be None"
    if not description.strip():
        return False, "Description cannot be empty or whitespace"
    return True, ""
```

### ID Validation

```python
def validate_id(task_id: int, tasks: list[Task]) -> tuple[bool, str]:
    """
    Validate task ID exists.

    Rules:
    - Must be positive integer (>= 1)
    - Must exist in tasks list

    Returns:
        (is_valid, error_message)
    """
    if not isinstance(task_id, int):
        return False, "Task ID must be an integer"
    if task_id < 1:
        return False, "Task ID must be positive"
    if not any(task.id == task_id for task in tasks):
        return False, f"Task not found: ID {task_id}"
    return True, ""
```

---

## Summary

**Core Entity**: Task (id, title, description, completed)

**State Management**: TaskManagerAgent (tasks list, next_id counter)

**Key Invariants**:
- Unique, auto-incrementing IDs
- Non-empty title and description
- In-memory only (no persistence)
- Simple list-based storage

**Validation**: Explicit rules for all inputs via ValidationAgent

**Ready for Implementation**: Data model fully specified, aligned with constitution, ready for task breakdown in `/sp.tasks`.
