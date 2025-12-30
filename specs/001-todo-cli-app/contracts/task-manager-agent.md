# Contract: TaskManagerAgent

**Purpose**: Manages CRUD operations for tasks with in-memory storage.

**Responsibility**: Maintain task list state, enforce unique IDs, provide task operations.

## State

```python
tasks: list[Task]      # In-memory list of all tasks
next_id: int           # Counter for generating unique IDs (starts at 1)
```

## Methods

### add_task

**Purpose**: Create a new task with unique ID.

**Signature**:
```python
def add_task(self, title: str, description: str) -> Task:
    """
    Create and add a new task to the task list.

    Args:
        title: Task title (must be non-empty, validated by caller)
        description: Task description (must be non-empty, validated by caller)

    Returns:
        The newly created Task object with assigned ID

    Raises:
        ValueError: If title or description are invalid (should be pre-validated)
    """
```

**Preconditions**:
- `title` is non-empty and non-whitespace (validated by ValidationAgent)
- `description` is non-empty and non-whitespace (validated by ValidationAgent)

**Postconditions**:
- New Task created with `id=next_id`, `completed=False`
- Task appended to `tasks` list
- `next_id` incremented by 1
- Returns the new Task object

**Example**:
```python
task = task_manager.add_task("Buy groceries", "Milk, eggs, bread")
# task.id == 1 (if first task)
# task.completed == False
# task_manager.next_id == 2
```

---

### delete_task

**Purpose**: Remove a task from the list by ID.

**Signature**:
```python
def delete_task(self, task_id: int) -> bool:
    """
    Delete a task by ID.

    Args:
        task_id: The unique ID of the task to delete

    Returns:
        True if task was deleted, False if task not found

    Notes:
        next_id is NOT decremented after deletion
    """
```

**Preconditions**:
- `task_id` is a positive integer

**Postconditions**:
- If task exists: Task removed from `tasks` list, returns `True`
- If task not found: No changes made, returns `False`
- `next_id` remains unchanged (IDs never reused)

**Example**:
```python
success = task_manager.delete_task(1)
# success == True if task ID 1 existed
# Task with ID 1 no longer in tasks list
# next_id unchanged
```

---

### update_task

**Purpose**: Modify title and/or description of an existing task.

**Signature**:
```python
def update_task(
    self,
    task_id: int,
    title: str | None = None,
    description: str | None = None
) -> Task | None:
    """
    Update a task's title and/or description.

    Args:
        task_id: The unique ID of the task to update
        title: New title (optional, None means no change)
        description: New description (optional, None means no change)

    Returns:
        Updated Task object if found, None if task not found

    Notes:
        - At least one of title or description must be provided
        - completed status is not modified by this method
    """
```

**Preconditions**:
- `task_id` is a positive integer
- At least one of `title` or `description` is not None
- If provided, `title` is non-empty and non-whitespace (validated by caller)
- If provided, `description` is non-empty and non-whitespace (validated by caller)

**Postconditions**:
- If task exists:
  - Task's title updated if `title` provided
  - Task's description updated if `description` provided
  - Task's `completed` status unchanged
  - Returns updated Task object
- If task not found: No changes made, returns `None`

**Example**:
```python
updated = task_manager.update_task(1, title="Buy organic groceries")
# updated.title == "Buy organic groceries"
# updated.description unchanged
# updated.completed unchanged
```

---

### toggle_complete

**Purpose**: Toggle the completion status of a task.

**Signature**:
```python
def toggle_complete(self, task_id: int) -> Task | None:
    """
    Toggle a task's completed status.

    Args:
        task_id: The unique ID of the task to toggle

    Returns:
        Updated Task object if found, None if task not found
    """
```

**Preconditions**:
- `task_id` is a positive integer

**Postconditions**:
- If task exists:
  - Task's `completed` flipped (`True` → `False`, `False` → `True`)
  - Returns updated Task object
- If task not found: No changes made, returns `None`

**Example**:
```python
task = task_manager.toggle_complete(1)
# If task.completed was False, now True
# If task.completed was True, now False
```

---

### get_all_tasks

**Purpose**: Retrieve all tasks for display.

**Signature**:
```python
def get_all_tasks(self) -> list[Task]:
    """
    Get all tasks in the system.

    Returns:
        List of all Task objects (may be empty)

    Notes:
        Returns a reference to the internal list (not a copy)
        Caller should not modify the returned list directly
    """
```

**Preconditions**: None

**Postconditions**:
- Returns `tasks` list (may be empty)
- Order is insertion order (order tasks were added)

**Example**:
```python
all_tasks = task_manager.get_all_tasks()
# all_tasks == [] if no tasks
# all_tasks == [task1, task2, task3] if tasks exist
```

---

### get_task_by_id

**Purpose**: Find a specific task by ID.

**Signature**:
```python
def get_task_by_id(self, task_id: int) -> Task | None:
    """
    Find a task by its unique ID.

    Args:
        task_id: The unique ID of the task to find

    Returns:
        Task object if found, None if not found
    """
```

**Preconditions**:
- `task_id` is a positive integer

**Postconditions**:
- If task exists: Returns the Task object
- If task not found: Returns `None`

**Example**:
```python
task = task_manager.get_task_by_id(1)
# task is Task object if ID 1 exists
# task is None if ID 1 doesn't exist
```

---

## Invariants

- All tasks in `tasks` list have unique IDs
- `next_id` is always greater than any existing task ID
- `next_id` only increments, never decrements
- Task IDs are never reused (even after deletion)
- All tasks in list have valid title and description (non-empty)

## Error Handling

- Invalid inputs are caught by ValidationAgent before reaching TaskManager
- TaskManager assumes inputs are pre-validated
- Returns `None` or `False` for "not found" cases (not exceptions)
- Only raises exceptions for truly exceptional cases (e.g., data corruption)

## Thread Safety

**Not thread-safe** - Single-threaded CLI application, no concurrent access expected.

## Performance Characteristics

- `add_task`: O(1) - append to list
- `delete_task`: O(n) - linear search + remove
- `update_task`: O(n) - linear search + modify
- `toggle_complete`: O(n) - linear search + modify
- `get_all_tasks`: O(1) - return reference
- `get_task_by_id`: O(n) - linear search

Where n = number of tasks in list (expected < 100 for Phase I).
