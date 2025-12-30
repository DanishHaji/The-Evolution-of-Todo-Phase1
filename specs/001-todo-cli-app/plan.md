# Implementation Plan: CLI Todo Application

**Branch**: `001-todo-cli-app` | **Date**: 2025-12-30 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-todo-cli-app/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build an in-memory CLI Todo application with five core operations: Add, View, Update, Delete, and Mark Complete. The application will use an agent-based architecture with TaskManager, Validation, and CLIInteraction agents, each with specialized skills. Implementation follows Spec-Driven Development with Test-First approach, using Python 3.13+ and command pattern for CLI interactions.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: UV (package manager), standard library only (no external frameworks for Phase I)
**Storage**: In-memory (list data structure), no persistence
**Testing**: pytest (for unit and integration tests in future phases)
**Target Platform**: Cross-platform CLI (Windows, macOS, Linux)
**Project Type**: Single project (command-line application)
**Performance Goals**: <1 second response for all operations, instant display for task list viewing
**Constraints**: In-memory only (data lost on exit), single-user, no concurrent access, Python 3.13+ required
**Scale/Scope**: Phase I - Basic CRUD operations, ~5 core features, <1000 LOC expected

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Core Principles Compliance

**✅ I. Spec-Driven Development (NON-NEGOTIABLE)**
- Constitution defines agents and skills: TaskManagerAgent, ValidationAgent, CLIInteractionAgent
- Specification complete with acceptance criteria
- This plan documents architectural decisions
- Tasks will break down into testable units
- Will follow Red-Green-Refactor cycle

**✅ II. Agent-Based Architecture**
- Three specialized agents with single responsibilities:
  - TaskManagerAgent: CRUD operations
  - ValidationAgent: Input validation
  - CLIInteractionAgent: User I/O
- Six reusable skills: Add, Delete, Update, View, ToggleComplete, ListFormatting
- Clear interfaces between agents
- Explicit state management in TaskManager

**✅ III. In-Memory Data Model**
- Task class with id, title, description, completed fields
- Auto-incrementing IDs starting from 1
- No persistence layer (Phase I requirement)

**✅ IV. Test-First Development**
- Tests will be written before implementation
- Will follow Red-Green-Refactor cycle
- Unit tests for each skill
- Integration tests for agent interactions

**✅ V. Clean Code and Simplicity**
- PEP 8 style guidelines
- Type hints for all functions
- Small, focused functions
- YAGNI principles applied

**GATE RESULT: PASS** - All constitutional requirements met, no violations to justify

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py              # Task dataclass definition
├── agents/
│   ├── task_manager.py      # TaskManagerAgent (CRUD operations)
│   ├── validation.py        # ValidationAgent (input validation)
│   └── cli_interaction.py   # CLIInteractionAgent (REPL loop)
├── skills/
│   └── list_formatting.py   # ListFormattingSkill (display formatting)
└── main.py                  # Application entry point

tests/
├── unit/
│   ├── test_task.py
│   ├── test_task_manager.py
│   ├── test_validation.py
│   ├── test_cli_interaction.py
│   └── test_list_formatting.py
└── integration/
    └── test_end_to_end.py

pyproject.toml               # Python project configuration (UV)
README.md                    # Project documentation
```

**Structure Decision**: Single project structure selected as this is a standalone CLI application with no web/mobile components. Agent-based architecture maps to:
- `models/` - Task dataclass per constitution
- `agents/` - Three agents (TaskManager, Validation, CLIInteraction)
- `skills/` - Formatting skill separate from agents
- `tests/` - Unit tests for each component, integration for workflows
- No `services/` or `lib/` needed for Phase I simplicity

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

**No violations** - All constitutional requirements met. No complexity justification needed.

## Phase Deliverables

### Phase 0: Research ✅
- [x] `research.md` - Technical decisions documented
- [x] All NEEDS CLARIFICATION items resolved
- [x] Technology stack confirmed (Python 3.13+, UV, pytest)
- [x] Architecture patterns selected (Command Pattern, REPL, dataclass)

### Phase 1: Design ✅
- [x] `data-model.md` - Task model and relationships documented
- [x] `contracts/task-manager-agent.md` - TaskManager interface
- [x] `contracts/validation-agent.md` - Validation interface
- [x] `contracts/cli-interaction-agent.md` - CLI interface
- [x] `contracts/list-formatting-skill.md` - Formatting interface
- [x] `quickstart.md` - Developer guide created
- [x] Project structure defined and documented

### Phase 2: Task Breakdown (Next Step)
- [ ] Run `/sp.tasks` to generate `tasks.md`
- [ ] Tasks organized by user story priority (P1, P2, P3)
- [ ] Each task has clear acceptance criteria
- [ ] Dependencies identified between tasks

## Architecture Summary

**Pattern**: Agent-Based Architecture with Command Pattern

**Agents**:
1. **TaskManagerAgent**: Owns state (tasks list, next_id), provides CRUD operations
2. **ValidationAgent**: Stateless validator, returns (bool, str) tuples
3. **CLIInteractionAgent**: REPL loop, command routing, orchestrates other agents

**Skills**:
1. **ListFormattingSkill**: Stateless formatter, converts tasks to display strings

**Data Model**:
- **Task**: Dataclass with id, title, description, completed
- **Storage**: Python list (in-memory, temporary)

**Flow**: User → CLI (REPL) → Validation → TaskManager → Task Model → List Storage

## Implementation Strategy

**Test-Driven Development (TDD)**:
1. Write failing test (Red)
2. Implement minimum code to pass (Green)
3. Refactor for quality (Refactor)
4. Repeat for each component

**Order of Implementation** (by dependency):
1. Task model (no dependencies)
2. ValidationAgent (no dependencies)
3. TaskManagerAgent (depends on Task)
4. ListFormattingSkill (depends on Task)
5. CLIInteractionAgent (depends on all above)
6. Main entry point (wires everything together)
7. Integration tests (end-to-end scenarios)

**Quality Gates**:
- All tests pass before moving to next component
- Type hints present (mypy clean)
- PEP 8 compliant (black, flake8)
- Constitution compliance verified

## Next Steps

1. **Run `/sp.tasks`** to generate detailed task breakdown
2. Begin implementation following TDD approach
3. Complete tasks in priority order (P1 → P2 → P3)
4. Run tests continuously during development
5. Commit after completing each task
6. Create PR when feature complete

## Success Criteria (from Spec)

- [x] Specification complete with acceptance scenarios
- [x] Plan documents all architectural decisions
- [x] Data model defined with validation rules
- [x] Agent contracts specified with signatures
- [ ] All tasks defined and ready for implementation (**Next: /sp.tasks**)

---

**Planning Phase Complete** ✅

All Phase 0 and Phase 1 deliverables created. Ready to proceed with `/sp.tasks` for task breakdown.
