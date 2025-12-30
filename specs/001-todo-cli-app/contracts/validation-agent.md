# Contract: ValidationAgent

**Purpose**: Validate user inputs before processing by other agents.

**Responsibility**: Centralized input validation with clear error messages.

## State

None - Stateless agent (all methods can be static).

## Methods

### validate_title

**Purpose**: Validate task title input.

**Signature**:
```python
@staticmethod
def validate_title(title: str | None) -> tuple[bool, str]:
    """
    Validate task title.

    Args:
        title: The title string to validate (may be None)

    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if valid, False otherwise
        - error_message: Empty string if valid, error description if invalid

    Validation Rules:
        - Must not be None
        - Must not be empty string after strip()
        - Must not be whitespace-only
    """
```

**Validation Rules**:
1. Title must not be `None`
2. Title must not be empty string (`""`)
3. Title must not be whitespace-only (` `, `\t`, `\n`, etc.)
4. After `.strip()`, must have at least 1 character

**Examples**:
```python
# Valid titles
validate_title("Buy groceries")          # (True, "")
validate_title("  Task  ")                # (True, "") - whitespace stripped
validate_title("A")                       # (True, "") - single character OK

# Invalid titles
validate_title(None)                      # (False, "Title cannot be None")
validate_title("")                        # (False, "Title cannot be empty")
validate_title("   ")                     # (False, "Title cannot be whitespace-only")
validate_title("\t\n")                    # (False, "Title cannot be whitespace-only")
```

---

### validate_description

**Purpose**: Validate task description input.

**Signature**:
```python
@staticmethod
def validate_description(description: str | None) -> tuple[bool, str]:
    """
    Validate task description.

    Args:
        description: The description string to validate (may be None)

    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if valid, False otherwise
        - error_message: Empty string if valid, error description if invalid

    Validation Rules:
        - Must not be None
        - Must not be empty string after strip()
        - Must not be whitespace-only
    """
```

**Validation Rules**:
1. Description must not be `None`
2. Description must not be empty string (`""`)
3. Description must not be whitespace-only
4. After `.strip()`, must have at least 1 character

**Examples**:
```python
# Valid descriptions
validate_description("Milk, eggs, bread")  # (True, "")
validate_description("  Details  ")        # (True, "") - whitespace stripped
validate_description("X")                  # (True, "") - single character OK

# Invalid descriptions
validate_description(None)                 # (False, "Description cannot be None")
validate_description("")                   # (False, "Description cannot be empty")
validate_description("   ")                # (False, "Description cannot be whitespace-only")
```

---

### validate_task_id

**Purpose**: Validate task ID input and check existence.

**Signature**:
```python
@staticmethod
def validate_task_id(task_id: Any, tasks: list[Task]) -> tuple[bool, str]:
    """
    Validate task ID format and existence.

    Args:
        task_id: The ID to validate (may be any type)
        tasks: List of existing tasks to check against

    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if valid and exists, False otherwise
        - error_message: Empty string if valid, error description if invalid

    Validation Rules:
        - Must be an integer
        - Must be positive (>= 1)
        - Must exist in tasks list
    """
```

**Validation Rules**:
1. `task_id` must be type `int` (not string, float, etc.)
2. `task_id` must be positive integer (>= 1)
3. A task with `task_id` must exist in `tasks` list

**Examples**:
```python
tasks = [Task(1, "A", "B"), Task(2, "C", "D")]

# Valid IDs
validate_task_id(1, tasks)                # (True, "")
validate_task_id(2, tasks)                # (True, "")

# Invalid IDs
validate_task_id("1", tasks)              # (False, "Task ID must be an integer")
validate_task_id(1.5, tasks)              # (False, "Task ID must be an integer")
validate_task_id(0, tasks)                # (False, "Task ID must be positive")
validate_task_id(-1, tasks)               # (False, "Task ID must be positive")
validate_task_id(999, tasks)              # (False, "Task not found: ID 999")
```

---

### validate_command_input

**Purpose**: Validate complete command input (optional helper).

**Signature**:
```python
@staticmethod
def validate_command_input(command: str | None) -> tuple[bool, str]:
    """
    Validate raw command input.

    Args:
        command: The raw command string from user input

    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if valid, False otherwise
        - error_message: Empty string if valid, error description if invalid

    Validation Rules:
        - Must not be None
        - Must not be empty after strip()
    """
```

**Validation Rules**:
1. Command must not be `None`
2. Command must not be empty after `.strip()`

**Examples**:
```python
# Valid commands
validate_command_input("add")             # (True, "")
validate_command_input("  view  ")        # (True, "")

# Invalid commands
validate_command_input(None)              # (False, "Command cannot be None")
validate_command_input("")                # (False, "Command cannot be empty")
validate_command_input("   ")             # (False, "Command cannot be empty")
```

---

## Return Format

All validation methods return a tuple: `(bool, str)`

**Success Case**:
```python
(True, "")  # Valid input, empty error message
```

**Failure Case**:
```python
(False, "Specific error message")  # Invalid input, descriptive error
```

## Error Messages

**Standard Error Messages**:
- `"Title cannot be None"`
- `"Title cannot be empty"`
- `"Title cannot be whitespace-only"`
- `"Description cannot be None"`
- `"Description cannot be empty"`
- `"Description cannot be whitespace-only"`
- `"Task ID must be an integer"`
- `"Task ID must be positive"`
- `"Task not found: ID {task_id}"`
- `"Command cannot be None"`
- `"Command cannot be empty"`

## Usage Pattern

**Typical validation flow**:

```python
validator = ValidationAgent()

# Validate title
is_valid, error = validator.validate_title(user_title)
if not is_valid:
    print(f"Error: {error}", file=sys.stderr)
    return

# Validate description
is_valid, error = validator.validate_description(user_desc)
if not is_valid:
    print(f"Error: {error}", file=sys.stderr)
    return

# Proceed with validated inputs
task = task_manager.add_task(user_title, user_desc)
```

## Design Decisions

**Why tuple return instead of exceptions?**
- Validation failures are expected user errors, not exceptional conditions
- Tuple pattern allows graceful error handling without try-except blocks
- Easier to test (check return value, no need to catch exceptions)
- Clear separation: validation errors vs system errors

**Why static methods?**
- No state needed for validation logic
- Can be used without instantiating ValidationAgent
- Pure functions: same input always produces same output
- Easier to test and reason about

**Why pass tasks list to validate_task_id?**
- Validation needs to check existence in current state
- Keeps ValidationAgent stateless
- Caller (CLIInteractionAgent) has access to TaskManager
- Explicit dependency (clearer than hidden state)

## Thread Safety

**Thread-safe** - All methods are stateless static functions with no shared state.

## Performance Characteristics

- `validate_title`: O(1) - simple string checks
- `validate_description`: O(1) - simple string checks
- `validate_task_id`: O(n) - linear search through tasks list
- `validate_command_input`: O(1) - simple string checks

Where n = number of tasks (expected < 100 for Phase I).
