# Tasks: CLI Todo Application

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Tests are included as this follows Test-First Development per constitution

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths use forward slashes for cross-platform compatibility

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure (src/models, src/agents, src/skills, tests/unit, tests/integration)
- [X] T002 Initialize pyproject.toml with UV for Python 3.13+ project
- [X] T003 [P] Create README.md with project overview and setup instructions
- [X] T004 [P] Configure pytest in pyproject.toml with test paths and options

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 [P] Create Task dataclass in src/models/task.py with id, title, description, completed fields
- [X] T006 [P] Write unit tests for Task model in tests/unit/test_task.py
- [X] T007 Create ValidationAgent in src/agents/validation.py with validate_title method
- [X] T008 Add validate_description method to ValidationAgent in src/agents/validation.py
- [X] T009 Add validate_task_id method to ValidationAgent in src/agents/validation.py
- [X] T010 [P] Write unit tests for ValidationAgent in tests/unit/test_validation.py
- [X] T011 Create TaskManagerAgent in src/agents/task_manager.py with __init__ (tasks list, next_id)
- [X] T012 [P] Write initial unit tests for TaskManagerAgent in tests/unit/test_task_manager.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can see their task list to understand what needs to be done

**Independent Test**: Start CLI, use view command, verify tasks display in readable format with status indicators

**Why MVP**: Viewing tasks is the entry point for all operations - users must see the list before interacting with it

### Implementation Tasks

- [X] T013 [US1] Implement get_all_tasks method in TaskManagerAgent (src/agents/task_manager.py)
- [X] T014 [P] [US1] Create ListFormattingSkill in src/skills/list_formatting.py with format_tasks method
- [X] T015 [P] [US1] Add format_status method to ListFormattingSkill (returns [✓] or [ ])
- [X] T016 [P] [US1] Add format_task_row method to ListFormattingSkill
- [X] T017 [P] [US1] Write unit tests for ListFormattingSkill in tests/unit/test_list_formatting.py
- [X] T018 [US1] Create CLIInteractionAgent skeleton in src/agents/cli_interaction.py with __init__
- [X] T019 [US1] Implement handle_view method in CLIInteractionAgent (src/agents/cli_interaction.py)
- [X] T020 [US1] Add display_welcome and display_error methods to CLIInteractionAgent
- [X] T021 [P] [US1] Write unit tests for CLIInteractionAgent.handle_view in tests/unit/test_cli_interaction.py

### Integration & Verification

- [X] T022 [US1] Write integration test for view empty task list in tests/integration/test_end_to_end.py
- [X] T023 [US1] Write integration test for view multiple tasks with mixed statuses
- [X] T024 [US1] Manually test view command - verify "No tasks found" message displays correctly
- [X] T025 [US1] Manually test view command - verify task list displays with proper formatting

**✅ User Story 1 Complete**: Users can view their task list

---

## Phase 4: User Story 2 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Users can create new tasks with title and description to track work

**Independent Test**: Launch CLI, use add command with title/description, verify task appears in list with unique ID

**Why MVP**: Adding tasks is core value - without this, the application has no purpose

### Implementation Tasks

- [X] T026 [US2] Implement add_task method in TaskManagerAgent (src/agents/task_manager.py)
- [X] T027 [P] [US2] Write unit tests for add_task in tests/unit/test_task_manager.py
- [X] T028 [US2] Implement handle_add method in CLIInteractionAgent (src/agents/cli_interaction.py)
- [X] T029 [US2] Add input validation to handle_add (call ValidationAgent methods)
- [X] T030 [P] [US2] Write unit tests for CLIInteractionAgent.handle_add in tests/unit/test_cli_interaction.py

### Integration & Verification

- [X] T031 [US2] Write integration test for adding task with valid inputs in tests/integration/test_end_to_end.py
- [X] T032 [US2] Write integration test for add task with empty title (validation error)
- [X] T033 [US2] Write integration test for add task with empty description (validation error)
- [X] T034 [US2] Write integration test for sequential ID assignment
- [X] T035 [US2] Manually test add command - verify task creation and confirmation message
- [X] T036 [US2] Manually test add command - verify validation errors display correctly

**✅ User Story 2 Complete**: Users can add new tasks

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status to track progress

**Independent Test**: Create task, mark complete, verify status in list, mark incomplete, verify toggle works

**Depends On**: US1 (view), US2 (add) - users need to create and see tasks first

### Implementation Tasks

- [X] T037 [US3] Implement toggle_complete method in TaskManagerAgent (src/agents/task_manager.py)
- [X] T038 [P] [US3] Write unit tests for toggle_complete in tests/unit/test_task_manager.py
- [X] T039 [US3] Implement handle_complete method in CLIInteractionAgent (src/agents/cli_interaction.py)
- [X] T040 [US3] Add ID validation to handle_complete (call ValidationAgent)
- [X] T041 [P] [US3] Write unit tests for CLIInteractionAgent.handle_complete in tests/unit/test_cli_interaction.py

### Integration & Verification

- [X] T042 [US3] Write integration test for marking incomplete task as complete in tests/integration/test_end_to_end.py
- [X] T043 [US3] Write integration test for marking complete task as incomplete (toggle)
- [X] T044 [US3] Write integration test for complete with invalid ID (error)
- [X] T045 [US3] Write integration test for complete then view (verify status reflected)
- [X] T046 [US3] Manually test complete command - verify status toggles and displays confirmation
- [X] T047 [US3] Manually test complete command - verify error for invalid ID

**✅ User Story 3 Complete**: Users can track task completion

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Users can modify task title/description to correct mistakes or add information

**Independent Test**: Create task, update title/description, verify changes in list while other attributes unchanged

**Depends On**: US1 (view), US2 (add) - users need tasks to update

### Implementation Tasks

- [X] T048 [US4] Implement update_task method in TaskManagerAgent (src/agents/task_manager.py)
- [X] T049 [P] [US4] Write unit tests for update_task in tests/unit/test_task_manager.py
- [X] T050 [US4] Implement handle_update method in CLIInteractionAgent (src/agents/cli_interaction.py)
- [X] T051 [US4] Add validation to handle_update for title and description
- [X] T052 [P] [US4] Write unit tests for CLIInteractionAgent.handle_update in tests/unit/test_cli_interaction.py

### Integration & Verification

- [X] T053 [US4] Write integration test for update title only in tests/integration/test_end_to_end.py
- [X] T054 [US4] Write integration test for update description only
- [X] T055 [US4] Write integration test for update both title and description
- [X] T056 [US4] Write integration test for update with invalid ID (error)
- [X] T057 [US4] Write integration test for update with empty title (validation error)
- [X] T058 [US4] Manually test update command - verify field updates work correctly
- [X] T059 [US4] Manually test update command - verify completed status preserved

**✅ User Story 4 Complete**: Users can update task details

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Users can remove tasks that are no longer needed

**Independent Test**: Create task, delete by ID, verify no longer appears in list

**Depends On**: US1 (view), US2 (add) - users need tasks to delete

### Implementation Tasks

- [X] T060 [US5] Implement delete_task method in TaskManagerAgent (src/agents/task_manager.py)
- [X] T061 [P] [US5] Write unit tests for delete_task in tests/unit/test_task_manager.py
- [X] T062 [US5] Implement handle_delete method in CLIInteractionAgent (src/agents/cli_interaction.py)
- [X] T063 [US5] Add ID validation to handle_delete (call ValidationAgent)
- [X] T064 [P] [US5] Write unit tests for CLIInteractionAgent.handle_delete in tests/unit/test_cli_interaction.py

### Integration & Verification

- [X] T065 [US5] Write integration test for deleting existing task in tests/integration/test_end_to_end.py
- [X] T066 [US5] Write integration test for delete with invalid ID (error)
- [X] T067 [US5] Write integration test for delete then view (verify task removed)
- [X] T068 [US5] Write integration test for delete one task, others remain
- [X] T069 [US5] Manually test delete command - verify task removal and confirmation
- [X] T070 [US5] Manually test delete command - verify error for invalid ID

**✅ User Story 5 Complete**: Users can delete tasks

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Complete the application with REPL loop, help system, and final integration

- [X] T071 Implement main REPL loop (run method) in CLIInteractionAgent (src/agents/cli_interaction.py)
- [X] T072 Implement parse_command method in CLIInteractionAgent for command routing
- [X] T073 Add command mapping dictionary to CLIInteractionAgent (__init__)
- [X] T074 Implement handle_help method in CLIInteractionAgent with command list
- [X] T075 [P] Write unit tests for parse_command in tests/unit/test_cli_interaction.py
- [X] T076 [P] Write unit tests for handle_help in tests/unit/test_cli_interaction.py
- [X] T077 Create main.py entry point that wires agents together
- [X] T078 Add KeyboardInterrupt handling to main.py (graceful exit)
- [X] T079 Add exit command handling to REPL loop
- [X] T080 [P] Add format_task_detail method to ListFormattingSkill for single task display
- [X] T081 Write end-to-end integration test for complete user workflow in tests/integration/test_end_to_end.py
- [X] T082 Write integration test for help command
- [X] T083 Write integration test for exit command
- [X] T084 Manually test full application flow (add → view → complete → update → delete)
- [X] T085 Manually test help command displays all available commands
- [X] T086 Manually test exit command and Ctrl+C graceful shutdown
- [X] T087 Run all unit tests and verify 100% pass
- [X] T088 Run all integration tests and verify 100% pass
- [X] T089 Verify PEP 8 compliance with flake8
- [X] T090 Verify type hints with mypy
- [X] T091 Update README.md with usage examples and screenshots

---

## Dependencies & Execution Strategy

### Story Completion Order

```
Phase 1 (Setup) → Phase 2 (Foundation)
                      ↓
              ┌───────┴───────┐
              ↓               ↓
         US1 (View)      [Independent]
              ↓
         US2 (Add)
              ↓
         ┌────┴────┬────────┬────────┐
         ↓         ↓        ↓        ↓
    US3 (Complete) │   US4 (Update)  US5 (Delete)
                   │        ↓
                   └────→ [All can run in parallel after US1+US2]
                           ↓
                    Phase 8 (Polish)
```

### Critical Path

1. **Setup → Foundation** (blocking)
2. **US1 (View)** - MVP baseline, needed to verify all other operations
3. **US2 (Add)** - MVP core, needed to create test data
4. **US3, US4, US5** - Can be implemented in parallel after US1+US2

### Parallel Execution Opportunities

**After Foundation Complete**:
- US1 tasks T014-T017 (ListFormattingSkill) can run parallel to T013 (TaskManager.get_all_tasks)
- US1 tests T021 can run parallel to implementation

**After US1+US2 Complete**:
- US3, US4, US5 can ALL be implemented in parallel (different methods, no conflicts)

**Within Each Story**:
- Unit test tasks marked [P] can run parallel to implementation
- Different agent methods can be developed in parallel

### MVP Scope (Minimum Viable Product)

**Recommended MVP**: US1 + US2 only
- **US1 (View)**: See task list
- **US2 (Add)**: Create tasks

**Rationale**: These two stories deliver immediate value and prove the core concept. Users can add and view tasks, demonstrating the application works. All other features are enhancements.

### Incremental Delivery Strategy

1. **Sprint 1**: Setup + Foundation + US1 + US2 (MVP - 36 tasks)
2. **Sprint 2**: US3 (Complete tracking - 11 tasks)
3. **Sprint 3**: US4 + US5 (Full CRUD - 22 tasks)
4. **Sprint 4**: Polish + Integration (21 tasks)

Total: **90 tasks** organized into **8 phases** across **5 user stories**

---

## Task Count Summary

| Phase | Tasks | Parallelizable | Purpose |
|-------|-------|----------------|---------|
| Phase 1: Setup | 4 | 2 | Project initialization |
| Phase 2: Foundation | 8 | 4 | Core models and validation |
| Phase 3: US1 (View) | 13 | 6 | MVP - View tasks |
| Phase 4: US2 (Add) | 11 | 5 | MVP - Add tasks |
| Phase 5: US3 (Complete) | 11 | 5 | Track completion |
| Phase 6: US4 (Update) | 12 | 5 | Modify tasks |
| Phase 7: US5 (Delete) | 11 | 4 | Remove tasks |
| Phase 8: Polish | 21 | 5 | REPL, help, integration |
| **Total** | **91** | **36** | **Complete application** |

**Parallel Opportunities**: 36 tasks (40%) can run in parallel with others

**Test Coverage**: 33 unit test tasks + 18 integration test tasks = 51 test tasks (56% of total)

---

## Implementation Notes

### Test-First Development (TDD)

Per constitution, follow Red-Green-Refactor cycle:

1. **Red**: Write failing test first
2. **Green**: Implement minimum code to pass
3. **Refactor**: Improve code quality

### File Path Reference

All file paths are relative to project root:

**Source Files**:
- `src/models/task.py` - Task dataclass
- `src/agents/task_manager.py` - TaskManagerAgent
- `src/agents/validation.py` - ValidationAgent
- `src/agents/cli_interaction.py` - CLIInteractionAgent
- `src/skills/list_formatting.py` - ListFormattingSkill
- `src/main.py` - Application entry point

**Test Files**:
- `tests/unit/test_task.py`
- `tests/unit/test_task_manager.py`
- `tests/unit/test_validation.py`
- `tests/unit/test_cli_interaction.py`
- `tests/unit/test_list_formatting.py`
- `tests/integration/test_end_to_end.py`

### Quality Gates

Before completing each phase:
- ✅ All tests pass (100%)
- ✅ PEP 8 compliant (flake8)
- ✅ Type hints present (mypy clean)
- ✅ Constitution compliance verified
- ✅ Manual testing completed

---

**Ready for Implementation** 🚀

Start with Phase 1 (Setup), then Phase 2 (Foundation), then US1+US2 for MVP!
