# Quickstart: CLI Todo Application

**Feature**: CLI Todo Application
**Branch**: 001-todo-cli-app
**Date**: 2025-12-30
**Target Audience**: Developers implementing this feature

## Overview

This quickstart guide provides the essential information needed to implement the CLI Todo Application following the spec-driven development workflow.

## Prerequisites

- Python 3.13+ installed
- UV package manager installed
- Git repository cloned
- On branch `001-todo-cli-app`

## Project Structure

```
Phase 1/
├── src/
│   ├── models/
│   │   └── task.py              # Task dataclass
│   ├── agents/
│   │   ├── task_manager.py      # TaskManagerAgent
│   │   ├── validation.py        # ValidationAgent
│   │   └── cli_interaction.py   # CLIInteractionAgent
│   ├── skills/
│   │   └── list_formatting.py   # ListFormattingSkill
│   └── main.py                  # Application entry point
├── tests/
│   ├── unit/
│   │   ├── test_task_manager.py
│   │   ├── test_validation.py
│   │   ├── test_cli_interaction.py
│   │   └── test_list_formatting.py
│   └── integration/
│       └── test_end_to_end.py
├── specs/
│   └── 001-todo-cli-app/
│       ├── spec.md              # Feature specification (done)
│       ├── plan.md              # Implementation plan (done)
│       ├── research.md          # Technical research (done)
│       ├── data-model.md        # Data structures (done)
│       ├── contracts/           # Agent contracts (done)
│       ├── quickstart.md        # This file
│       └── tasks.md             # Task breakdown (next step)
├── pyproject.toml               # Python project config
└── README.md                    # Project documentation
```

## Architecture Overview

### Agent-Based Design

```
┌─────────────────────────────────────────┐
│       CLIInteractionAgent               │
│  (Main loop, command routing, I/O)      │
└────────────┬────────────────────────────┘
             │
             ├──────────┬────────────┐
             ▼          ▼            ▼
      ┌────────────┐ ┌──────────┐ ┌──────────┐
      │TaskManager │ │Validation│ │List      │
      │  Agent     │ │  Agent   │ │Formatting│
      └─────┬──────┘ └──────────┘ └──────────┘
            │
            ▼
       ┌────────┐
       │ Task   │
       │ Model  │
       └────────┘
            │
            ▼
      ┌──────────┐
      │In-Memory │
      │List      │
      └──────────┘
```

### Data Flow Example (Add Task)

```
User → CLIInteractionAgent.handle_add()
    → ValidationAgent.validate_title(title)
    → ValidationAgent.validate_description(desc)
    → TaskManagerAgent.add_task(title, desc)
    → Create Task(id, title, desc, completed=False)
    → Append to tasks list
    → Return success message
```

## Key Contracts

### Task Model

```python
@dataclass
class Task:
    id: int              # Auto-generated, unique, positive
    title: str           # Non-empty, required
    description: str     # Non-empty, required
    completed: bool = False  # Default False
```

### TaskManagerAgent

**Methods**:
- `add_task(title, desc) -> Task`
- `delete_task(id) -> bool`
- `update_task(id, title?, desc?) -> Task | None`
- `toggle_complete(id) -> Task | None`
- `get_all_tasks() -> list[Task]`
- `get_task_by_id(id) -> Task | None`

**State**:
- `tasks: list[Task]` - In-memory task list
- `next_id: int` - ID counter (starts at 1)

### ValidationAgent

**Methods** (all static):
- `validate_title(title) -> (bool, str)`
- `validate_description(desc) -> (bool, str)`
- `validate_task_id(id, tasks) -> (bool, str)`

**Returns**: `(is_valid, error_message)` tuple

### CLIInteractionAgent

**Methods**:
- `run()` - Main REPL loop
- `handle_add()` - Add new task
- `handle_delete()` - Delete task by ID
- `handle_update()` - Update task details
- `handle_view()` - Display all tasks
- `handle_complete()` - Toggle completion status
- `handle_help()` - Show help text

**Commands**:
- `add` - Interactive task creation
- `delete` - Remove task by ID
- `update` - Modify task fields
- `view` - List all tasks
- `complete` - Toggle task status
- `help` - Show commands
- `exit` - Quit application

### ListFormattingSkill

**Methods** (all static):
- `format_tasks(tasks) -> str` - Format task list as table
- `format_task_row(task) -> str` - Format single task
- `format_status(completed) -> str` - Returns `[✓]` or `[ ]`
- `format_task_detail(task) -> str` - Full task details

## Implementation Steps (Test-First)

### Phase 1: Setup

1. Create project structure (directories)
2. Initialize `pyproject.toml` with UV
3. Set up pytest configuration

### Phase 2: Task Model (Red-Green-Refactor)

1. **Red**: Write tests for Task model
   - Test valid task creation
   - Test invalid IDs
   - Test empty title/description
2. **Green**: Implement Task dataclass
3. **Refactor**: Add validation in `__post_init__`

### Phase 3: ValidationAgent (Red-Green-Refactor)

1. **Red**: Write tests for each validation method
   - Valid inputs
   - None inputs
   - Empty inputs
   - Whitespace-only inputs
   - Invalid IDs
2. **Green**: Implement validation methods
3. **Refactor**: Extract common validation logic

### Phase 4: TaskManagerAgent (Red-Green-Refactor)

1. **Red**: Write tests for each CRUD operation
   - Add task
   - Delete task (exists/not found)
   - Update task (exists/not found)
   - Toggle complete
   - Get all tasks
   - Get task by ID
2. **Green**: Implement TaskManagerAgent methods
3. **Refactor**: Optimize lookup operations if needed

### Phase 5: ListFormattingSkill (Red-Green-Refactor)

1. **Red**: Write tests for formatting
   - Empty list
   - Single task
   - Multiple tasks
   - Truncation
   - Status indicators
2. **Green**: Implement formatting methods
3. **Refactor**: Improve column alignment

### Phase 6: CLIInteractionAgent (Red-Green-Refactor)

1. **Red**: Write tests for each handler
   - Mock input/output
   - Test error handling
   - Test command routing
2. **Green**: Implement REPL loop and handlers
3. **Refactor**: Extract common patterns

### Phase 7: Integration Tests

1. Write end-to-end tests simulating user sessions
2. Test complete workflows (add → view → complete → delete)
3. Test error scenarios

### Phase 8: Main Entry Point

1. Wire up dependencies
2. Create application entry point
3. Handle KeyboardInterrupt gracefully

## Development Commands

### Setup Environment

```bash
# Create virtual environment (if needed)
python -m venv .venv

# Activate environment
# Windows
.venv\Scripts\activate
# Unix/Mac
source .venv/bin/activate

# Install dependencies with UV
uv pip install -e ".[dev]"
```

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_task_manager.py

# Run specific test
pytest tests/unit/test_task_manager.py::test_add_task
```

### Run Application

```bash
# Run from project root
python src/main.py

# Or if installed
todo-cli
```

### Code Quality

```bash
# Format code
black src/ tests/

# Check style
flake8 src/ tests/

# Type checking
mypy src/
```

## Configuration Files

### pyproject.toml

```toml
[project]
name = "todo-cli-app"
version = "0.1.0"
description = "Phase I CLI Todo Application"
requires-python = ">=3.13"
dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-cov>=4.0.0",
    "black>=23.0.0",
    "flake8>=6.0.0",
    "mypy>=1.0.0",
]

[project.scripts]
todo-cli = "main:main"

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]

[tool.black]
line-length = 88
target-version = ['py313']

[tool.mypy]
python_version = "3.13"
strict = true
warn_return_any = true
warn_unused_configs = true
```

## Testing Guidelines

### Unit Test Example

```python
# tests/unit/test_task_manager.py
import pytest
from src.models.task import Task
from src.agents.task_manager import TaskManagerAgent

def test_add_task():
    # Arrange
    manager = TaskManagerAgent()

    # Act
    task = manager.add_task("Buy groceries", "Milk, eggs, bread")

    # Assert
    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs, bread"
    assert task.completed == False
    assert len(manager.tasks) == 1
    assert manager.next_id == 2
```

### Integration Test Example

```python
# tests/integration/test_end_to_end.py
from src.agents.task_manager import TaskManagerAgent
from src.agents.validation import ValidationAgent
from src.agents.cli_interaction import CLIInteractionAgent

def test_complete_workflow(monkeypatch):
    # Setup
    task_manager = TaskManagerAgent()
    validator = ValidationAgent()
    cli = CLIInteractionAgent(task_manager, validator)

    # Simulate user input
    inputs = iter(["Buy groceries", "Milk, eggs, bread"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    # Add task
    cli.handle_add()

    # Verify
    tasks = task_manager.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Buy groceries"
```

## Common Patterns

### Validation Pattern

```python
# In CLIInteractionAgent methods
is_valid, error = self.validator.validate_title(title)
if not is_valid:
    self.display_error(error)
    return
```

### Error Handling Pattern

```python
try:
    # Operation
    task = self.task_manager.delete_task(task_id)
    if task:
        print(f"Task deleted: ID {task_id}")
    else:
        self.display_error(f"Task not found: ID {task_id}")
except Exception as e:
    self.display_error(f"An error occurred: {e}")
```

## Success Criteria

Before marking implementation complete, verify:

- ✅ All unit tests pass
- ✅ All integration tests pass
- ✅ Code follows PEP 8 style
- ✅ Type hints present and mypy passes
- ✅ All contracts implemented as specified
- ✅ Constitution requirements met
- ✅ Acceptance scenarios from spec pass
- ✅ Manual testing completed

## Next Steps

1. Run `/sp.tasks` to generate task breakdown
2. Begin implementation following TDD approach
3. Complete each task phase (Red → Green → Refactor)
4. Run tests continuously
5. Commit after each completed task
6. Create PR when all tasks complete

## References

- [spec.md](spec.md) - Feature specification
- [plan.md](plan.md) - Implementation plan
- [research.md](research.md) - Technical decisions
- [data-model.md](data-model.md) - Data structures
- [contracts/](contracts/) - Agent interface contracts
- [Constitution](../../.specify/memory/constitution.md) - Project principles

## Support

For questions or clarifications:
1. Review spec and contracts first
2. Check constitution for principles
3. Consult with team if ambiguous
4. Document decisions in ADRs if needed

---

**Ready to implement?** Run `/sp.tasks` to generate the detailed task breakdown!
