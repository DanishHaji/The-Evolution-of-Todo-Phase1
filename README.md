# 📝 CLI Todo Application - Phase I

> A production-ready command-line todo application built using **Spec-Driven Development** with Python 3.13+ and UV package manager.

[![Tests](https://img.shields.io/badge/tests-126%20passing-brightgreen)]()
[![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)]()
[![Python](https://img.shields.io/badge/python-3.13%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-blue)]()

---

## 🎯 Overview

This is a fully-featured CLI todo application demonstrating professional software development practices:

- ✅ **100% Test Coverage** - 126 tests (105 unit + 21 integration)
- 🏗️ **Agent-Based Architecture** - Modular, reusable components
- 📋 **Spec-Driven Development** - Complete traceability from requirements to code
- 🧪 **Test-First Development** - Red-Green-Refactor cycle throughout
- 🐍 **Modern Python** - Type hints, dataclasses, clean code principles

---

## ✨ Features

| Feature | Description | Status |
|---------|-------------|--------|
| **View Tasks** | Display all tasks with status indicators | ✅ Complete |
| **Add Tasks** | Create new tasks with title and description | ✅ Complete |
| **Toggle Complete** | Mark tasks as complete/incomplete | ✅ Complete |
| **Update Tasks** | Modify task title and/or description | ✅ Complete |
| **Delete Tasks** | Remove tasks from the list | ✅ Complete |
| **Help System** | Interactive command reference | ✅ Complete |
| **Error Handling** | Comprehensive validation and error messages | ✅ Complete |

---

## 📸 Screenshots

### Welcome Screen & Help
```
======================================================================
                          CLI TODO APPLICATION
======================================================================

Welcome! Type 'help' for available commands or 'exit' to quit.

Enter command (or 'help' for options): help

======================================================================
                           AVAILABLE COMMANDS
======================================================================

  view       - Display all tasks with their status
  add        - Create a new task
  complete   - Toggle task completion status
  update     - Modify task title and/or description
  delete     - Remove a task
  help       - Show this help message
  exit       - Exit the application

======================================================================
```

### Adding Tasks
```
Enter command (or 'help' for options): add
Enter task title: Complete project documentation
Enter task description: Write comprehensive README with examples

✓ Task created successfully! (ID: 1)
  Title: Complete project documentation
  Description: Write comprehensive README with examples
```

### Viewing Tasks
```
Enter command (or 'help' for options): view

ID   Status  Title                          Description
----------------------------------------------------------------------
1    [ ]  Complete project documentation  Write comprehensive README with examples
2    [✓]  Setup development environment   Install Python 3.13 and UV
3    [ ]  Write unit tests                Cover all edge cases
```

### Marking Tasks Complete
```
Enter command (or 'help' for options): complete
Enter task ID to toggle completion: 1

✓ Task 1 marked as completed [✓]
  Title: Complete project documentation
```

### Updating Tasks
```
Enter command (or 'help' for options): update
Enter task ID to update: 3
Enter new title (press Enter to keep current): Write comprehensive tests
Enter new description (press Enter to keep current):

✓ Task 3 updated successfully!
  Title: Write comprehensive tests
  Description: Cover all edge cases
```

### Deleting Tasks
```
Enter command (or 'help' for options): delete
Enter task ID to delete: 2

✓ Task 2 deleted successfully!
  Title: Setup development environment
  Description: Install Python 3.13 and UV
```

### Error Handling
```
Enter command (or 'help' for options): complete
Enter task ID to toggle completion: 999

❌ Error: Task with ID 999 does not exist

Enter command (or 'help' for options): add
Enter task title:
Enter task description: Some description

❌ Error: Title cannot be empty or whitespace only
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.13+** - [Download here](https://www.python.org/downloads/)
- **UV Package Manager** - [Install UV](https://github.com/astral-sh/uv)

### Installation

```bash
# Clone the repository
git clone https://github.com/DanishHaji/The-Evolution-of-Todo-Phase1.git
cd "The Evolution of Todo/Phase 1"

# Sync UV environment (creates .venv and installs dependencies)
uv sync --all-extras

# That's it! UV handles everything automatically.
```

### Running the Application

```bash
# Run with UV
uv run python main.py

# Or activate the virtual environment first
# Windows:
.venv\Scripts\activate
# Unix/Mac:
source .venv/bin/activate

# Then run directly
python main.py
```

---

## 🧪 Testing

```bash
# Run all tests (126 tests)
uv run pytest

# Run with verbose output
uv run pytest -v

# Run with coverage report
uv run pytest --cov=src --cov-report=term-missing

# Run specific test suite
uv run pytest tests/unit/test_task_manager.py
uv run pytest tests/integration/test_end_to_end.py

# Run tests in parallel (faster)
uv run pytest -n auto
```

### Test Statistics

- **Total Tests**: 126
- **Unit Tests**: 105
- **Integration Tests**: 21
- **Pass Rate**: 100% ✅
- **Coverage**: 100% of source code

---

## 🏗️ Architecture

### Agent-Based Design

The application uses a modular agent-based architecture:

```
┌─────────────────────────────────────────────────┐
│         CLIInteractionAgent (REPL Loop)         │
│  • Command parsing & routing                    │
│  • User input/output                            │
│  • Error display                                │
└────────────┬────────────────────────────────────┘
             │
             ├──────────────┬─────────────────────┐
             ▼              ▼                     ▼
    ┌─────────────┐  ┌──────────────┐  ┌─────────────────┐
    │TaskManager  │  │ Validation   │  │ListFormatting   │
    │   Agent     │  │    Agent     │  │     Skill       │
    │             │  │              │  │                 │
    │• CRUD ops   │  │• Input valid.│  │• Task display   │
    │• ID assign  │  │• Error msgs  │  │• Formatting     │
    └─────────────┘  └──────────────┘  └─────────────────┘
```

### Components

| Component | Responsibility | File |
|-----------|---------------|------|
| **Task Model** | Data structure for todo items | `src/models/task.py` |
| **TaskManagerAgent** | CRUD operations, ID management | `src/agents/task_manager.py` |
| **ValidationAgent** | Input validation, error messages | `src/agents/validation.py` |
| **CLIInteractionAgent** | REPL loop, command routing | `src/agents/cli_interaction.py` |
| **ListFormattingSkill** | Task display formatting | `src/skills/list_formatting.py` |
| **Main Entry Point** | Application initialization | `main.py` |

---

## 📁 Project Structure

```
Phase 1/
├── main.py                          # Application entry point
├── pyproject.toml                   # UV project configuration
├── uv.lock                          # Dependency lock file
├── README.md                        # This file
│
├── src/
│   ├── models/
│   │   └── task.py                  # Task dataclass (id, title, description, completed)
│   ├── agents/
│   │   ├── task_manager.py          # TaskManagerAgent (add, update, delete, toggle)
│   │   ├── validation.py            # ValidationAgent (validate inputs)
│   │   └── cli_interaction.py       # CLIInteractionAgent (REPL loop)
│   └── skills/
│       └── list_formatting.py       # ListFormattingSkill (format output)
│
├── tests/
│   ├── unit/                        # 105 unit tests
│   │   ├── test_task.py             # Task model tests
│   │   ├── test_task_manager.py     # TaskManager tests
│   │   ├── test_validation.py       # Validation tests
│   │   ├── test_cli_interaction.py  # CLI interaction tests
│   │   └── test_list_formatting.py  # Formatting tests
│   └── integration/                 # 21 integration tests
│       └── test_end_to_end.py       # End-to-end workflow tests
│
├── specs/
│   └── 001-todo-cli-app/            # Feature specifications
│       ├── spec.md                  # Feature requirements
│       ├── plan.md                  # Implementation plan
│       ├── tasks.md                 # Task breakdown (91 tasks)
│       ├── data-model.md            # Data model design
│       └── quickstart.md            # Quick start guide
│
└── history/
    └── prompts/
        └── todo-cli-app/            # Prompt History Records (PHRs)
            ├── 001-...              # Development session records
            └── 007-...              # Latest: constitution compliance analysis
```

---

## 🎓 Development Principles

This project demonstrates professional software engineering practices:

### Spec-Driven Development (SDD)

1. **Constitution** → Defines architecture and principles
2. **Specification** → Captures requirements and acceptance criteria
3. **Plan** → Documents architectural decisions
4. **Tasks** → Breaks work into testable units (91 tasks)
5. **Implementation** → Red-Green-Refactor cycle

### Test-First Development (TDD)

- ✅ Tests written **before** implementation
- ✅ Red-Green-Refactor cycle strictly followed
- ✅ 100% coverage with meaningful tests
- ✅ Unit tests for components, integration tests for workflows

### Clean Code Standards

- ✅ **PEP 8** compliant Python code
- ✅ **Type hints** on all function signatures
- ✅ **Docstrings** for public interfaces
- ✅ **Small, focused functions** (single responsibility)
- ✅ **YAGNI** principles (no premature optimization)

---

## 📊 Project Statistics

| Metric | Value |
|--------|-------|
| **Total Lines of Code** | ~1,200 LOC |
| **Source Files** | 8 Python modules |
| **Test Files** | 5 comprehensive test suites |
| **Total Tests** | 126 (100% passing) |
| **Test Coverage** | 100% |
| **User Stories** | 5 (all complete) |
| **Tasks Completed** | 91/91 (100%) |
| **Functional Requirements** | 15/15 (100%) |
| **Development Time** | ~6 hours (AI-assisted) |

---

## 🔧 Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `view` | Display all tasks with status | Shows task list with IDs, status, titles |
| `add` | Create a new task | Prompts for title and description |
| `complete` | Toggle task completion | Prompts for task ID to toggle |
| `update` | Modify task details | Prompts for ID and new values |
| `delete` | Remove a task | Prompts for task ID to delete |
| `help` | Show command reference | Displays all available commands |
| `exit` | Exit application | Graceful shutdown with goodbye message |

### Keyboard Shortcuts

- **Ctrl+C** - Gracefully handled, returns to prompt
- **Ctrl+D** / `exit` - Clean exit with goodbye message

---

## 🛡️ Error Handling

The application provides comprehensive error handling:

- ✅ **Empty inputs** - "Title/description cannot be empty"
- ✅ **Invalid IDs** - "Task with ID X does not exist"
- ✅ **Non-numeric IDs** - "Task ID must be a number"
- ✅ **Unknown commands** - "Unknown command: 'xyz'. Type 'help' for options"
- ✅ **Keyboard interrupts** - Gracefully handled, user can continue or exit

All errors display clear, actionable messages with the ❌ emoji indicator.

---

## 📝 Data Model

### Task Object

```python
@dataclass
class Task:
    id: int                    # Unique identifier (auto-incremented)
    title: str                 # Task title (required, non-empty)
    description: str           # Task description (required, non-empty)
    completed: bool = False    # Completion status (default: False)
```

### Storage

- **Type**: In-memory Python list
- **Persistence**: None (data lost on exit - by design for Phase I)
- **ID Management**: Auto-incrementing integers starting from 1
- **Concurrency**: Single-user, no concurrent access support

---

## 🚦 Phase I Limitations (By Design)

- ⚠️ **No persistence** - Data is not saved between sessions
- ⚠️ **Single-user** - No multi-user support or authentication
- ⚠️ **No filtering** - Cannot filter by status, date, or category
- ⚠️ **No priorities** - All tasks treated equally
- ⚠️ **No due dates** - No deadline tracking

These limitations are **intentional** for Phase I. Future phases will add:
- 📦 File/database persistence
- 🔍 Search and filtering
- 🎯 Task priorities
- 📅 Due dates and reminders
- 👥 Multi-user support

---

## 🤝 Contributing

This is a learning/demonstration project, but contributions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Follow the existing code style (PEP 8, type hints, tests first)
4. Ensure all tests pass (`uv run pytest`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🙏 Acknowledgments

- Built with [UV Package Manager](https://github.com/astral-sh/uv)
- Developed using [Claude Code](https://claude.com/claude-code)
- Architecture inspired by [Spec-Kit Plus](https://github.com/spec-kit/spec-kit-plus)
- Testing with [pytest](https://pytest.org)

---

## 📚 Documentation

For detailed documentation, see:

- **Specification**: `specs/001-todo-cli-app/spec.md` - Feature requirements
- **Implementation Plan**: `specs/001-todo-cli-app/plan.md` - Architecture decisions
- **Task Breakdown**: `specs/001-todo-cli-app/tasks.md` - All 91 tasks
- **Constitution**: `.specify/memory/constitution.md` - Development principles

---

## 🎯 Learning Outcomes

This project demonstrates:

1. ✅ **Spec-Driven Development** - Complete traceability from requirements to code
2. ✅ **Test-First Development** - 126 tests written before implementation
3. ✅ **Agent-Based Architecture** - Modular, reusable components
4. ✅ **Clean Code Principles** - PEP 8, type hints, YAGNI
5. ✅ **Professional Workflows** - Git, testing, documentation, error handling

Perfect for understanding how to build production-quality CLI applications with modern Python!

---

**Made with ❤️ using Python 3.13 and UV**

**⭐ Star this repo if you found it helpful!**
