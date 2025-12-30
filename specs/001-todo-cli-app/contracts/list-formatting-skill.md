# Contract: ListFormattingSkill

**Purpose**: Format task list for readable CLI display.

**Responsibility**: Convert task data into formatted text output with clear visual indicators.

## State

None - Stateless skill (can be implemented as static methods or standalone functions).

## Methods

### format_tasks

**Purpose**: Format a list of tasks for display.

**Signature**:
```python
@staticmethod
def format_tasks(tasks: list[Task]) -> str:
    """
    Format tasks for CLI display.

    Args:
        tasks: List of Task objects to format (may be empty)

    Returns:
        Formatted string ready for printing

    Format:
        - Header row with column titles
        - Separator row
        - One row per task with aligned columns
        - Status indicators: [✓] for completed, [ ] for incomplete
    """
```

**Output Format**:
```
ID  Status  Title                Description
--  ------  -------------------  --------------------------
1   [ ]     Buy groceries        Milk, eggs, bread
2   [✓]     Finish project       Complete Phase I implementation
3   [ ]     Call dentist         Schedule appointment for next week
```

**Empty List**:
```python
format_tasks([])  # Returns: "No tasks found."
```

---

### format_task_row

**Purpose**: Format a single task as a table row.

**Signature**:
```python
@staticmethod
def format_task_row(task: Task) -> str:
    """
    Format a single task as a table row.

    Args:
        task: Task object to format

    Returns:
        Formatted string for one row (without newline)

    Format:
        "{id}   {status}   {title}   {description}"
        Where status is [✓] or [ ]
    """
```

**Examples**:
```python
task1 = Task(1, "Buy groceries", "Milk, eggs, bread", False)
format_task_row(task1)
# Returns: "1   [ ]     Buy groceries        Milk, eggs, bread"

task2 = Task(2, "Finish project", "Complete Phase I", True)
format_task_row(task2)
# Returns: "2   [✓]     Finish project       Complete Phase I"
```

---

### format_status

**Purpose**: Convert completion status to visual indicator.

**Signature**:
```python
@staticmethod
def format_status(completed: bool) -> str:
    """
    Format completion status as visual indicator.

    Args:
        completed: Boolean completion status

    Returns:
        "[✓]" if completed is True
        "[ ]" if completed is False
    """
```

**Examples**:
```python
format_status(True)   # Returns: "[✓]"
format_status(False)  # Returns: "[ ]"
```

---

### format_task_detail

**Purpose**: Format a single task with full details (for update/complete confirmation).

**Signature**:
```python
@staticmethod
def format_task_detail(task: Task) -> str:
    """
    Format a single task with full details.

    Args:
        task: Task object to format

    Returns:
        Multi-line formatted string with task details

    Format:
        Task ID: {id}
        Title: {title}
        Description: {description}
        Status: {Completed/Incomplete}
    """
```

**Example**:
```python
task = Task(1, "Buy groceries", "Milk, eggs, bread", False)
print(format_task_detail(task))

# Output:
# Task ID: 1
# Title: Buy groceries
# Description: Milk, eggs, bread
# Status: Incomplete
```

---

## Formatting Rules

### Column Widths

Suggested column widths for table format:
- **ID**: 4 characters (right-aligned)
- **Status**: 6 characters (centered)
- **Title**: 20 characters (left-aligned, truncate if longer)
- **Description**: 30 characters (left-aligned, truncate if longer)

**Truncation Example**:
```python
long_title = "This is a very long task title that exceeds the column width"
formatted = format_task_row(Task(1, long_title, "Description", False))
# Title displayed as: "This is a very lon..."
```

### Status Indicators

- Completed: `[✓]` (checkmark character)
- Incomplete: `[ ]` (empty square brackets)

**Alternative ASCII-only**:
- Completed: `[X]` (if checkmark not supported)
- Incomplete: `[ ]`

### Text Alignment

- ID: Right-aligned (numbers align on right)
- Status: Centered
- Title: Left-aligned
- Description: Left-aligned

### Empty State

When no tasks exist:
```
No tasks found.
```

Single line message, no table headers.

---

## Usage Examples

### Display All Tasks

```python
tasks = task_manager.get_all_tasks()
output = ListFormattingSkill.format_tasks(tasks)
print(output)
```

### Display Single Task Details

```python
task = task_manager.get_task_by_id(1)
if task:
    output = ListFormattingSkill.format_task_detail(task)
    print(output)
```

### Format Status for Display

```python
task = task_manager.get_task_by_id(1)
status_icon = ListFormattingSkill.format_status(task.completed)
print(f"Task {task.id}: {status_icon} {task.title}")
# Output: "Task 1: [ ] Buy groceries"
```

---

## Design Decisions

**Why separate formatting skill?**
- Separation of concerns (display logic separate from business logic)
- Reusable across different display contexts
- Easy to modify formatting without touching agents
- Follows Single Responsibility Principle

**Why table format instead of list format?**
- More information visible at a glance
- Clear visual separation of fields
- Professional appearance
- Industry standard for CLI tools

**Why static methods?**
- No state needed for formatting
- Pure functions (same input → same output)
- Can be used without instantiation
- Easier to test

**Why truncate long text instead of wrapping?**
- Keeps table format clean and aligned
- Prevents visual clutter
- Full details available via detail view
- User can expand if needed (future enhancement)

---

## Character Encoding

**UTF-8 Required**:
- Checkmark character (✓) requires UTF-8 support
- Fallback to ASCII `[X]` if UTF-8 not available
- Detection logic:
  ```python
  import sys
  use_unicode = sys.stdout.encoding == 'utf-8'
  status = "[✓]" if use_unicode and completed else "[X]" if completed else "[ ]"
  ```

---

## Future Enhancements (Out of Scope for Phase I)

**Not Implemented**:
- Color coding (completed tasks in green, etc.)
- Sorting options (by ID, title, status)
- Filtering (show only completed/incomplete)
- Pagination for long lists
- Dynamic column widths based on content
- Export to CSV/JSON formats

**Deferred to Future Phases**:
- Phase II: Color support via colorama
- Phase III: Advanced formatting options
- Phase IV: Multiple output formats

---

## Thread Safety

**Thread-safe** - All methods are stateless pure functions with no shared state.

## Performance Characteristics

- `format_tasks`: O(n) - one pass through task list
- `format_task_row`: O(1) - constant time per task
- `format_status`: O(1) - simple conditional
- `format_task_detail`: O(1) - string formatting only

Where n = number of tasks (expected < 100 for Phase I).

---

## Testing Considerations

**Test Cases**:
- Empty task list
- Single task (completed and incomplete)
- Multiple tasks (mixed statuses)
- Long titles/descriptions (truncation)
- UTF-8 vs ASCII environments
- Proper alignment and spacing

**Sample Test**:
```python
def test_format_completed_task():
    task = Task(1, "Buy groceries", "Milk, eggs", True)
    result = ListFormattingSkill.format_status(task.completed)
    assert result == "[✓]"

def test_format_empty_list():
    result = ListFormattingSkill.format_tasks([])
    assert result == "No tasks found."
```
