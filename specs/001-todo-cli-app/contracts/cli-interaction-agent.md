# Contract: CLIInteractionAgent

**Purpose**: Handle user interaction through command-line interface.

**Responsibility**: REPL loop, command parsing, input/output, orchestrate validation and task operations.

## Dependencies

- `TaskManagerAgent`: For task CRUD operations
- `ValidationAgent`: For input validation
- `ListFormattingSkill`: For displaying tasks

## State

```python
task_manager: TaskManagerAgent     # Reference to task manager
validator: ValidationAgent          # Reference to validator
running: bool                       # Loop control flag
```

## Methods

### __init__

**Purpose**: Initialize agent with dependencies.

**Signature**:
```python
def __init__(
    self,
    task_manager: TaskManagerAgent,
    validator: ValidationAgent
):
    """
    Initialize CLI interaction agent.

    Args:
        task_manager: TaskManagerAgent instance for task operations
        validator: ValidationAgent instance for input validation
    """
```

---

### run

**Purpose**: Start the main REPL loop.

**Signature**:
```python
def run(self) -> None:
    """
    Run the main command loop (REPL).

    Loop continues until user enters 'exit' command or interrupts (Ctrl+C).

    Flow:
        1. Display prompt
        2. Read user input
        3. Parse command
        4. Execute command handler
        5. Display result
        6. Repeat
    """
```

**Behavior**:
- Display welcome message on start
- Show `todo> ` prompt for each command
- Read line from stdin
- Parse and execute command
- Handle errors gracefully (don't crash)
- Continue loop until exit command or KeyboardInterrupt

**Example Session**:
```
Welcome to Todo CLI!
Type 'help' for available commands.

todo> view
No tasks found.

todo> add
Enter title: Buy groceries
Enter description: Milk, eggs, bread
Task added successfully: ID 1

todo> view
ID  Status  Title            Description
--  ------  ---------------  ------------------
1   [ ]     Buy groceries    Milk, eggs, bread

todo> exit
Goodbye!
```

---

### parse_command

**Purpose**: Parse raw input into command and arguments.

**Signature**:
```python
def parse_command(self, input_str: str) -> tuple[str, list[str]]:
    """
    Parse user input into command and arguments.

    Args:
        input_str: Raw input string from user

    Returns:
        Tuple of (command, arguments)
        - command: The command name (lowercase)
        - arguments: List of argument strings (may be empty)

    Example:
        "add task details" -> ("add", ["task", "details"])
        "view" -> ("view", [])
        "  VIEW  " -> ("view", [])
    """
```

**Parsing Rules**:
- Strip leading/trailing whitespace
- Convert command to lowercase
- Split on whitespace
- First token is command, rest are arguments

---

### handle_add

**Purpose**: Handle 'add' command - create new task.

**Signature**:
```python
def handle_add(self) -> None:
    """
    Handle add command - interactive task creation.

    Flow:
        1. Prompt for title
        2. Validate title
        3. Prompt for description
        4. Validate description
        5. Call task_manager.add_task()
        6. Display success message with task ID
    """
```

**Interaction**:
```
todo> add
Enter title: Buy groceries
Enter description: Milk, eggs, bread
Task added successfully: ID 1
```

**Error Handling**:
```
todo> add
Enter title:
Error: Title cannot be empty
```

---

### handle_delete

**Purpose**: Handle 'delete' command - remove task by ID.

**Signature**:
```python
def handle_delete(self) -> None:
    """
    Handle delete command - remove task by ID.

    Flow:
        1. Prompt for task ID
        2. Validate ID (format and existence)
        3. Call task_manager.delete_task()
        4. Display success or not-found message
    """
```

**Interaction**:
```
todo> delete
Enter task ID: 1
Task deleted successfully: ID 1
```

**Error Handling**:
```
todo> delete
Enter task ID: 999
Error: Task not found: ID 999
```

---

### handle_update

**Purpose**: Handle 'update' command - modify task details.

**Signature**:
```python
def handle_update(self) -> None:
    """
    Handle update command - modify task title/description.

    Flow:
        1. Prompt for task ID
        2. Validate ID (format and existence)
        3. Display current task details
        4. Prompt for new title (Enter to skip)
        5. Prompt for new description (Enter to skip)
        6. Validate non-empty inputs
        7. Call task_manager.update_task()
        8. Display updated task
    """
```

**Interaction**:
```
todo> update
Enter task ID: 1
Current: Buy groceries - Milk, eggs, bread
Enter new title (Enter to skip): Buy organic groceries
Enter new description (Enter to skip):
Task updated successfully: ID 1
```

---

### handle_view

**Purpose**: Handle 'view' command - display all tasks.

**Signature**:
```python
def handle_view(self) -> None:
    """
    Handle view command - display all tasks.

    Flow:
        1. Call task_manager.get_all_tasks()
        2. If empty, display "No tasks found"
        3. Otherwise, format and display tasks
    """
```

**Interaction**:
```
todo> view
ID  Status  Title            Description
--  ------  ---------------  ------------------
1   [ ]     Buy groceries    Milk, eggs, bread
2   [✓]     Finish project   Complete Phase I
```

**Empty State**:
```
todo> view
No tasks found.
```

---

### handle_complete

**Purpose**: Handle 'complete' command - toggle task status.

**Signature**:
```python
def handle_complete(self) -> None:
    """
    Handle complete command - toggle task completion status.

    Flow:
        1. Prompt for task ID
        2. Validate ID (format and existence)
        3. Call task_manager.toggle_complete()
        4. Display new status
    """
```

**Interaction**:
```
todo> complete
Enter task ID: 1
Task marked as completed: ID 1

todo> complete
Enter task ID: 1
Task marked as incomplete: ID 1
```

---

### handle_help

**Purpose**: Handle 'help' command - display available commands.

**Signature**:
```python
def handle_help(self) -> None:
    """
    Handle help command - display command list and usage.

    Displays:
        - List of all commands
        - Brief description of each
        - Usage examples
    """
```

**Output**:
```
todo> help

Available commands:

  add       - Add a new task (interactive prompts)
  delete    - Delete a task by ID
  update    - Update task title/description
  view      - Display all tasks
  complete  - Toggle task completion status
  help      - Show this help message
  exit      - Exit the application

Examples:
  todo> add
  todo> view
  todo> complete
```

---

### display_welcome

**Purpose**: Display welcome message on startup.

**Signature**:
```python
def display_welcome(self) -> None:
    """
    Display welcome message when application starts.
    """
```

**Output**:
```
Welcome to Todo CLI!
Type 'help' for available commands.
```

---

### display_error

**Purpose**: Display error message to user.

**Signature**:
```python
def display_error(self, message: str) -> None:
    """
    Display error message to stderr.

    Args:
        message: Error message to display
    """
```

**Usage**:
```python
self.display_error("Task not found: ID 999")
# Writes to sys.stderr: "Error: Task not found: ID 999"
```

---

## Command Mapping

Internal dictionary mapping command strings to handlers:

```python
self.commands = {
    "add": self.handle_add,
    "delete": self.handle_delete,
    "update": self.handle_update,
    "view": self.handle_view,
    "complete": self.handle_complete,
    "help": self.handle_help,
    "exit": None  # Special case handled in main loop
}
```

## Input/Output Conventions

**Standard Output (stdout)**:
- Success messages
- Task listings
- Help text
- Normal application output

**Standard Error (stderr)**:
- Error messages
- Validation failures
- Not-found errors

**Input Prompts**:
- Use clear, descriptive prompts
- Examples: `"Enter title: "`, `"Enter task ID: "`
- Show current values for update command

## Error Handling Strategy

**User Input Errors** (validation failures):
- Display clear error message
- Don't crash, return to prompt
- Allow user to retry

**System Errors** (unexpected exceptions):
- Log error details (if logging enabled)
- Display generic "An error occurred" message
- Return to prompt (graceful degradation)

**Keyboard Interrupt (Ctrl+C)**:
- Catch KeyboardInterrupt
- Display "Goodbye!" message
- Exit cleanly

## Workflow Examples

### Add Task Workflow

```
User Input → parse_command("add")
          → handle_add()
          → prompt for title
          → validator.validate_title(title)
          → prompt for description
          → validator.validate_description(desc)
          → task_manager.add_task(title, desc)
          → display success with task ID
```

### View Tasks Workflow

```
User Input → parse_command("view")
          → handle_view()
          → task_manager.get_all_tasks()
          → ListFormattingSkill.format(tasks)
          → print formatted output
```

### Complete Task Workflow

```
User Input → parse_command("complete")
          → handle_complete()
          → prompt for ID
          → validator.validate_task_id(id, tasks)
          → task_manager.toggle_complete(id)
          → display new status
```

## Design Decisions

**Why interactive prompts instead of command-line args?**
- More user-friendly for multi-field inputs
- Easier to validate each field separately
- Better error recovery (can re-prompt)
- Clearer user experience

**Why separate handlers for each command?**
- Single Responsibility Principle
- Easier to test individually
- Easier to add new commands
- Clear separation of concerns

**Why not use argparse or click?**
- Phase I focuses on simplicity (YAGNI)
- Interactive REPL experience preferred over one-shot commands
- Reduces external dependencies
- Sufficient for current requirements

## Thread Safety

**Not thread-safe** - Single-threaded CLI application, no concurrent access expected.

## Performance Characteristics

- Command parsing: O(1)
- Command execution: Depends on command (see TaskManagerAgent contract)
- Display output: O(n) where n = number of tasks
