<!--
Sync Impact Report:
- Version change: [UNVERSIONED] → 1.0.0
- Modified principles: Initial creation
- Added sections: Core Principles (5), Data Model, Development Workflow, Governance
- Removed sections: None
- Templates requiring updates:
  ✅ constitution.md created
  ⚠ plan-template.md - review needed
  ⚠ spec-template.md - review needed
  ⚠ tasks-template.md - review needed
- Follow-up TODOs: Review and align plan/spec/tasks templates with constitution
-->

# Evolution of Todo – Phase I Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All code MUST be generated through the Spec-Kit Plus workflow. Manual coding is strictly prohibited.

**Workflow sequence:**
1. Constitution defines system architecture, agents, and skills
2. Specification captures feature requirements
3. Plan documents architectural decisions
4. Tasks break down implementation into testable units
5. Implementation follows Red-Green-Refactor cycle

**Rationale:** Ensures all development is traceable, reviewable, and aligned with architectural decisions before code is written.

### II. Agent-Based Architecture
The system is composed of specialized agents, each with focused skills.

**Requirements:**
- Each agent has a single, well-defined responsibility
- Skills are reusable across project phases
- Agents communicate through clear interfaces
- State management is explicit and predictable

**Rationale:** Modular architecture enables reusability, testability, and maintainability across project evolution.

### III. In-Memory Data Model
Phase I uses in-memory data structures; no persistence layer.

**Task data model:**
```python
class Task:
    def __init__(self, id, title, description, completed=False):
        self.id = id              # Unique identifier (integer)
        self.title = title        # Task title (string)
        self.description = description  # Task description (string)
        self.completed = completed # Completion status (boolean)
```

**Constraints:**
- IDs are auto-incrementing integers starting from 1
- All fields are required except completed (defaults to False)
- No data persists between application restarts

**Rationale:** Simplifies Phase I implementation; persistence is deferred to future phases.

### IV. Test-First Development
Tests MUST be written and approved before implementation begins.

**Requirements:**
- Red-Green-Refactor cycle strictly enforced
- All features require test coverage
- Tests validate both happy paths and edge cases
- Integration tests for agent interactions

**Rationale:** Prevents rework, ensures specification compliance, and builds confidence in implementation correctness.

### V. Clean Code and Simplicity
Code must be readable, modular, and follow Python best practices.

**Standards:**
- Follow PEP 8 style guidelines
- Use type hints for function signatures
- Keep functions focused and small
- Avoid premature optimization
- Apply YAGNI (You Aren't Gonna Need It) principles

**Rationale:** Maintainable code enables faster iteration in future phases and reduces cognitive load.

## Data Model

### Task Object Structure
```python
class Task:
    id: int                    # Unique identifier
    title: str                 # Task title (required)
    description: str           # Task description (required)
    completed: bool = False    # Completion status
```

### Task Manager State
```python
tasks: list[Task] = []        # In-memory task storage
next_id: int = 1              # Auto-increment counter
```

## Agent Architecture

### CLI Agent
**Responsibility:** Main interface for user input; routes commands to skills

**Commands:**
- `add` - Add a new task
- `delete` - Delete a task by ID
- `update` - Update task details
- `view` - Display all tasks
- `complete` - Toggle task completion status
- `help` - Show available commands
- `exit` - Exit the application

### TaskManager Skills

#### AddTaskSkill
**Responsibility:** Create and add new tasks to the system

**Inputs:**
- title (string, required)
- description (string, required)

**Outputs:**
- Success: Task ID and confirmation message
- Failure: Error message with details

#### DeleteTaskSkill
**Responsibility:** Remove tasks by ID

**Inputs:**
- task_id (integer, required)

**Outputs:**
- Success: Confirmation message
- Failure: "Task not found" error

#### UpdateTaskSkill
**Responsibility:** Modify existing task details

**Inputs:**
- task_id (integer, required)
- title (string, optional)
- description (string, optional)

**Outputs:**
- Success: Updated task details
- Failure: "Task not found" or validation error

#### ViewTaskSkill
**Responsibility:** Display all tasks with formatting

**Inputs:** None

**Outputs:**
- List of all tasks with ID, title, description, and status
- Empty state message if no tasks exist

#### MarkCompleteSkill
**Responsibility:** Toggle task completion status

**Inputs:**
- task_id (integer, required)

**Outputs:**
- Success: Updated completion status
- Failure: "Task not found" error

## Development Workflow

### 1. Specification Phase
- Define feature requirements
- Capture acceptance criteria
- Identify edge cases and error scenarios
- Document inputs, outputs, and constraints

### 2. Planning Phase
- Design architectural approach
- Define module structure
- Identify dependencies
- Create architectural decision records (ADRs) when needed

### 3. Task Breakdown
- Decompose features into testable tasks
- Order tasks by dependencies
- Define test cases for each task
- Specify acceptance criteria

### 4. Implementation Phase
- Write tests (Red)
- Implement feature (Green)
- Refactor for quality (Refactor)
- Verify against specification

### 5. Verification
- Run all tests
- Validate against acceptance criteria
- Check compliance with constitution
- Document completion in PHR (Prompt History Record)

## Quality Standards

### Testing Requirements
- Unit tests for all skills
- Integration tests for agent interactions
- Edge case coverage
- Error path validation

### Code Quality
- Type hints required
- Docstrings for public functions
- PEP 8 compliance
- No hardcoded values (use constants)

### Documentation
- PHR for every development session
- ADRs for architectural decisions
- Inline comments for complex logic
- Clear error messages for users

## Technology Stack

**Language:** Python 3.13+

**Tools:**
- Claude Code - AI-powered code generation
- Spec-Kit Plus - Specification and workflow management
- pytest - Testing framework (future phases)

**Architecture Pattern:** Command pattern with skill-based delegation

## Governance

### Amendment Process
1. Propose changes with rationale
2. Document impact on existing code/specs
3. Update version according to semantic versioning:
   - MAJOR: Backward-incompatible principle changes
   - MINOR: New principles or sections added
   - PATCH: Clarifications or wording improvements
4. Update all dependent templates and artifacts
5. Create PHR documenting the change

### Compliance
- All PRs and implementations must verify compliance with this constitution
- Constitution-guardian agent enforces compliance proactively
- Violations must be addressed before proceeding

### Version Control
- This constitution is the authoritative source for project standards
- All code generation must align with these principles
- Complexity and deviations must be explicitly justified

### Continuous Improvement
- Constitution evolves with project phases
- Lessons learned are incorporated through amendments
- Each phase may introduce new principles while preserving core values

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30
