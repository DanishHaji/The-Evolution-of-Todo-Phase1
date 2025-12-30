# Research: CLI Todo Application

**Feature**: CLI Todo Application
**Branch**: 001-todo-cli-app
**Date**: 2025-12-30
**Phase**: 0 - Research & Decision Making

## Overview

This document captures research findings and technical decisions for implementing a Python CLI Todo application using an agent-based architecture with in-memory storage.

## Research Areas

### 1. Python CLI Architecture Patterns

**Decision**: Command Pattern with REPL Loop

**Rationale**:
- Clean separation between CLI interface and business logic
- Each command (add, delete, update, view, complete) maps to a command object/function
- REPL (Read-Eval-Print Loop) provides interactive experience
- Easily testable without terminal interaction
- Aligns with agent-based architecture (CLIInteractionAgent handles loop)

**Alternatives Considered**:
- **argparse with subcommands**: Rejected - better for one-shot CLI tools, not interactive sessions
- **Click framework**: Rejected - adds external dependency for Phase I, overkill for simple CRUD
- **Prompt Toolkit**: Rejected - rich features not needed for basic CLI, violates YAGNI

**Implementation Approach**:
```python
# Main CLI loop pattern
def main():
    while True:
        command = input("todo> ")
        if command == "exit":
            break
        execute_command(command)
```

### 2. Agent-Based Architecture in Python

**Decision**: Class-based agents with dependency injection

**Rationale**:
- Each agent as a Python class with clear responsibilities
- Skills as methods within agent classes
- TaskManager holds state, others are stateless
- Constructor injection for agent dependencies
- Follows Single Responsibility Principle

**Alternatives Considered**:
- **Function-based architecture**: Rejected - harder to manage state and dependencies
- **Module-based separation**: Rejected - less explicit interfaces, harder to test

**Implementation Structure**:
```python
class TaskManagerAgent:
    def __init__(self):
        self.tasks: list[Task] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: str) -> Task: ...
    def delete_task(self, task_id: int) -> bool: ...
    # ... other CRUD operations

class ValidationAgent:
    @staticmethod
    def validate_title(title: str) -> tuple[bool, str]: ...
    @staticmethod
    def validate_description(desc: str) -> tuple[bool, str]: ...
    @staticmethod
    def validate_id(task_id: int, tasks: list[Task]) -> tuple[bool, str]: ...

class CLIInteractionAgent:
    def __init__(self, task_manager: TaskManagerAgent, validator: ValidationAgent):
        self.task_manager = task_manager
        self.validator = validator

    def run(self): ...  # Main REPL loop
```

### 3. In-Memory Data Storage

**Decision**: Python list with dataclass for Task model

**Rationale**:
- Simple, built-in data structure
- O(n) lookup acceptable for small dataset (Phase I scope)
- Dataclass provides clean Task definition with type hints
- Easy to iterate for display operations
- Meets constitutional requirement for in-memory storage

**Alternatives Considered**:
- **Dictionary with ID keys**: Rejected - list is simpler, ID lookup not performance-critical
- **Named tuples**: Rejected - immutable, makes updates cumbersome
- **Plain dictionaries**: Rejected - dataclass provides better type safety and validation

**Task Model**:
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool = False
```

### 4. Input Validation Strategy

**Decision**: Dedicated ValidationAgent with explicit rules

**Rationale**:
- Centralized validation logic (DRY principle)
- Returns tuple of (is_valid, error_message) for clear error handling
- Whitespace-only strings treated as empty (spec requirement)
- ID validation checks existence in task list
- Reusable across all operations

**Validation Rules**:
- Title: Non-empty after strip(), not None
- Description: Non-empty after strip(), not None
- Task ID: Positive integer, exists in task list

**Error Messages**:
- Clear, actionable feedback
- Consistent format across operations
- Written to stderr for proper CLI conventions

### 5. CLI Output Formatting

**Decision**: Simple text formatting with status indicators

**Rationale**:
- Uses basic string formatting (f-strings)
- Clear visual distinction: `[✓]` for completed, `[ ]` for incomplete
- Tabular display for task list
- Follows CLI UX best practices
- No external dependencies (rich, colorama)

**Display Format**:
```
ID  Status  Title                Description
--  ------  -------------------  --------------------------
1   [ ]     Buy groceries        Milk, eggs, bread
2   [✓]     Finish project       Complete Phase I implementation
```

### 6. Command Parsing Strategy

**Decision**: Simple string splitting with command mapping

**Rationale**:
- Input format: `command [args]`
- Split on whitespace, first token is command
- Command dict maps strings to handler functions
- Simple enough for 7 commands (add, delete, update, view, complete, help, exit)
- Extensible for future commands

**Command Mapping**:
```python
commands = {
    "add": handle_add,
    "delete": handle_delete,
    "update": handle_update,
    "view": handle_view,
    "complete": handle_complete,
    "help": handle_help,
    "exit": None  # handled in main loop
}
```

### 7. Error Handling Approach

**Decision**: Try-except with specific error messages

**Rationale**:
- User-friendly error messages (not stack traces)
- Different handling for validation errors vs system errors
- Errors written to stderr
- Application continues running after errors (doesn't crash)
- Specific exception types for different error categories

**Error Categories**:
- Validation errors: Display message, prompt for retry
- Not found errors: "Task not found" with ID
- System errors: Unexpected failures, log and display generic message

### 8. Testing Strategy

**Decision**: pytest with unit and integration tests

**Rationale**:
- pytest is Python standard for testing
- Unit tests for each skill/method
- Integration tests for agent interactions
- Test fixtures for sample task data
- Mocking for CLI input/output during tests

**Test Structure**:
```
tests/
├── unit/
│   ├── test_task_manager.py
│   ├── test_validation.py
│   └── test_cli_interaction.py
└── integration/
    └── test_end_to_end.py
```

## Technical Decisions Summary

| Decision Area | Choice | Key Benefit |
|--------------|--------|-------------|
| CLI Pattern | Command Pattern + REPL | Clean separation, testable |
| Agent Structure | Class-based with DI | Clear responsibilities, easy to test |
| Data Storage | List with dataclass | Simple, type-safe, constitutional |
| Validation | Dedicated agent | Centralized, reusable, DRY |
| Output Format | Simple text with indicators | Clear, no dependencies |
| Command Parsing | String split + dict mapping | Simple, extensible |
| Error Handling | Try-except with categories | User-friendly, robust |
| Testing | pytest with unit/integration | Standard tool, comprehensive |

## Dependencies

### Required
- Python 3.13+ (specified in constitution)
- UV (package manager)

### Development Only
- pytest (testing framework)

### Standard Library Only
- dataclasses (Task model)
- typing (type hints)
- sys (stderr output)

**Rationale for Minimal Dependencies**:
- Aligns with YAGNI principle
- Reduces complexity for Phase I
- Standard library sufficient for all requirements
- External dependencies deferred to future phases when needed

## Architecture Diagram

```
┌─────────────────────────────────────────┐
│         CLIInteractionAgent             │
│  (Main REPL loop, command routing)      │
└─────────────┬───────────────────────────┘
              │
              ├──────────────┬─────────────┐
              │              │             │
              ▼              ▼             ▼
    ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
    │ TaskManager  │  │ Validation   │  │ListFormatting│
    │    Agent     │  │    Agent     │  │    Skill     │
    └──────────────┘  └──────────────┘  └──────────────┘
           │
           ▼
    ┌──────────────┐
    │  Task Model  │
    │  (dataclass) │
    └──────────────┘
           │
           ▼
    ┌──────────────┐
    │ In-Memory    │
    │ List Storage │
    └──────────────┘
```

## Performance Considerations

**Phase I Scope**:
- Task list expected to be < 100 items
- Linear search O(n) acceptable
- No optimization needed for MVP
- Performance goals easily met (<1 second per operation)

**Future Optimization Opportunities** (deferred to later phases):
- Dictionary lookup for O(1) ID access
- Caching for filtered views
- Batch operations
- Pagination for large lists

## Security Considerations

**Phase I Scope**:
- No authentication (single-user CLI)
- No network exposure
- No file system persistence
- Input validation prevents empty/malformed data

**Not Required**:
- SQL injection (no database)
- XSS/CSRF (no web interface)
- Privilege escalation (single user)

## Conclusion

All technical decisions align with constitution requirements, follow Python best practices, and apply YAGNI principles. The architecture is simple enough for Phase I while being extensible for future phases. No external dependencies beyond Python 3.13+ and development tools. Ready to proceed to Phase 1 design.
