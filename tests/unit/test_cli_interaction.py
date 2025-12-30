"""Unit tests for CLIInteractionAgent.

Tests CLI interaction methods including handle_view, display methods,
and command handling.
"""

import pytest
from io import StringIO
import sys
from src.agents.cli_interaction import CLIInteractionAgent
from src.agents.task_manager import TaskManagerAgent
from src.agents.validation import ValidationAgent
from src.models.task import Task


class TestCLIInteractionInit:
    """Test cases for CLIInteractionAgent initialization."""

    def test_init_with_agents(self):
        """Test initialization with TaskManager and ValidationAgent."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        assert cli_agent.task_manager is task_manager
        assert cli_agent.validation_agent is validation_agent


class TestDisplayWelcome:
    """Test cases for display_welcome method."""

    def test_display_welcome_prints_message(self, capsys):
        """Test that display_welcome prints welcome message."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        cli_agent.display_welcome()
        captured = capsys.readouterr()

        assert "TODO APPLICATION" in captured.out
        assert "Welcome" in captured.out
        assert "help" in captured.out


class TestDisplayError:
    """Test cases for display_error method."""

    def test_display_error_shows_message(self, capsys):
        """Test that display_error prints error message."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        cli_agent.display_error("Test error message")
        captured = capsys.readouterr()

        assert "Error" in captured.out
        assert "Test error message" in captured.out

    def test_display_error_includes_emoji(self, capsys):
        """Test that display_error includes error emoji."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        cli_agent.display_error("Something went wrong")
        captured = capsys.readouterr()

        assert "❌" in captured.out


class TestHandleView:
    """Test cases for handle_view method."""

    def test_handle_view_empty_task_list(self, capsys):
        """Test handle_view with no tasks."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        cli_agent.handle_view()
        captured = capsys.readouterr()

        assert "No tasks found" in captured.out

    def test_handle_view_single_task(self, capsys):
        """Test handle_view with one task."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task directly to task_manager
        task = Task(id=1, title="Test Task", description="Test Description", completed=False)
        task_manager.tasks.append(task)

        cli_agent.handle_view()
        captured = capsys.readouterr()

        assert "Test Task" in captured.out
        assert "Test Description" in captured.out
        assert "[ ]" in captured.out  # Incomplete status

    def test_handle_view_multiple_tasks(self, capsys):
        """Test handle_view with multiple tasks."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add multiple tasks
        task1 = Task(id=1, title="First", description="First task", completed=False)
        task2 = Task(id=2, title="Second", description="Second task", completed=True)
        task3 = Task(id=3, title="Third", description="Third task", completed=False)

        task_manager.tasks.extend([task1, task2, task3])

        cli_agent.handle_view()
        captured = capsys.readouterr()

        # Check all tasks appear
        assert "First" in captured.out
        assert "Second" in captured.out
        assert "Third" in captured.out

        # Check header is present
        assert "ID" in captured.out
        assert "Status" in captured.out

    def test_handle_view_shows_completion_status(self, capsys):
        """Test handle_view correctly shows task completion status."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add tasks with different statuses
        complete_task = Task(id=1, title="Done", description="Completed", completed=True)
        incomplete_task = Task(id=2, title="Pending", description="Not done", completed=False)

        task_manager.tasks.extend([complete_task, incomplete_task])

        cli_agent.handle_view()
        captured = capsys.readouterr()

        # Check status indicators
        assert "[✓]" in captured.out  # Completed
        assert "[ ]" in captured.out  # Incomplete


class TestHandleAdd:
    """Test cases for handle_add method."""

    def test_handle_add_creates_task_with_valid_inputs(self, capsys, monkeypatch):
        """Test handle_add creates task when inputs are valid."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock user inputs
        inputs = iter(["Buy groceries", "Milk, eggs, bread"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs))

        # Execute
        cli_agent.handle_add()

        # Verify task was created
        assert len(task_manager.tasks) == 1
        task = task_manager.tasks[0]
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.id == 1

        # Verify success message
        captured = capsys.readouterr()
        assert "Task created successfully" in captured.out
        assert "ID: 1" in captured.out

    def test_handle_add_rejects_empty_title(self, capsys, monkeypatch):
        """Test handle_add shows error for empty title."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock empty title input
        inputs = iter(["", "Valid description"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs))

        # Execute
        cli_agent.handle_add()

        # Verify no task was created
        assert len(task_manager.tasks) == 0

        # Verify error message
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "empty" in captured.out.lower() or "whitespace" in captured.out.lower()

    def test_handle_add_rejects_empty_description(self, capsys, monkeypatch):
        """Test handle_add shows error for empty description."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock valid title but empty description
        inputs = iter(["Valid Title", ""])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs))

        # Execute
        cli_agent.handle_add()

        # Verify no task was created
        assert len(task_manager.tasks) == 0

        # Verify error message
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "empty" in captured.out.lower() or "whitespace" in captured.out.lower()

    def test_handle_add_rejects_whitespace_only_title(self, capsys, monkeypatch):
        """Test handle_add shows error for whitespace-only title."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock whitespace title
        inputs = iter(["   ", "Valid description"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs))

        # Execute
        cli_agent.handle_add()

        # Verify no task was created
        assert len(task_manager.tasks) == 0

        # Verify error message
        captured = capsys.readouterr()
        assert "Error" in captured.out

    def test_handle_add_assigns_sequential_ids(self, capsys, monkeypatch):
        """Test handle_add assigns sequential IDs to multiple tasks."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add first task
        inputs1 = iter(["Task 1", "Description 1"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs1))
        cli_agent.handle_add()

        # Add second task
        inputs2 = iter(["Task 2", "Description 2"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs2))
        cli_agent.handle_add()

        # Verify sequential IDs
        assert len(task_manager.tasks) == 2
        assert task_manager.tasks[0].id == 1
        assert task_manager.tasks[1].id == 2

    def test_handle_add_displays_task_details(self, capsys, monkeypatch):
        """Test handle_add displays created task details."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        title = "Important Task"
        description = "Do this ASAP"

        inputs = iter([title, description])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs))

        cli_agent.handle_add()
        captured = capsys.readouterr()

        # Verify details appear in output
        assert title in captured.out
        assert description in captured.out
        assert "✓" in captured.out  # Success indicator


class TestHandleComplete:
    """Test cases for handle_complete method."""

    def test_handle_complete_toggles_task_to_completed(self, capsys, monkeypatch):
        """Test marking an incomplete task as complete."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task
        task = task_manager.add_task("Test Task", "Description")
        assert task.completed is False

        # Mock user input: task ID = 1
        monkeypatch.setattr('builtins.input', lambda _: "1")

        # Execute
        cli_agent.handle_complete()

        # Verify task is now completed
        assert task.completed is True

        # Verify success message
        captured = capsys.readouterr()
        assert "marked as completed" in captured.out
        assert "[✓]" in captured.out

    def test_handle_complete_toggles_task_to_incomplete(self, capsys, monkeypatch):
        """Test marking a complete task as incomplete."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a completed task
        task = task_manager.add_task("Test Task", "Description")
        task.completed = True

        # Mock user input
        monkeypatch.setattr('builtins.input', lambda _: "1")

        # Execute
        cli_agent.handle_complete()

        # Verify task is now incomplete
        assert task.completed is False

        # Verify success message
        captured = capsys.readouterr()
        assert "marked as incomplete" in captured.out
        assert "[ ]" in captured.out

    def test_handle_complete_with_invalid_id_shows_error(self, capsys, monkeypatch):
        """Test completing non-existent task shows error."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task (ID will be 1)
        task_manager.add_task("Test Task", "Description")

        # Try to complete task ID 999 (doesn't exist)
        monkeypatch.setattr('builtins.input', lambda _: "999")

        # Execute
        cli_agent.handle_complete()

        # Verify error message
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "does not exist" in captured.out

    def test_handle_complete_with_non_numeric_id_shows_error(self, capsys, monkeypatch):
        """Test completing with non-numeric ID shows error."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock invalid input
        monkeypatch.setattr('builtins.input', lambda _: "abc")

        # Execute
        cli_agent.handle_complete()

        # Verify error message
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "must be a number" in captured.out

    def test_handle_complete_displays_task_title(self, capsys, monkeypatch):
        """Test that completion message includes task title."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task with specific title
        task = task_manager.add_task("Important Task", "Description")

        # Mock user input
        monkeypatch.setattr('builtins.input', lambda _: "1")

        # Execute
        cli_agent.handle_complete()

        # Verify task title appears in output
        captured = capsys.readouterr()
        assert "Important Task" in captured.out


class TestHandleUpdate:
    """Test cases for handle_update method."""

    def test_handle_update_title_only(self, capsys, monkeypatch):
        """Test updating only the title."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        task = task_manager.add_task("Old Title", "Original Description")

        # Mock user inputs: ID, new title, empty description
        inputs = iter(["1", "New Title", ""])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        cli_agent.handle_update()

        # Verify title updated, description unchanged
        assert task.title == "New Title"
        assert task.description == "Original Description"

        captured = capsys.readouterr()
        assert "updated successfully" in captured.out

    def test_handle_update_description_only(self, capsys, monkeypatch):
        """Test updating only the description."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        task = task_manager.add_task("Original Title", "Old Description")

        # Mock user inputs: ID, empty title, new description
        inputs = iter(["1", "", "New Description"])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        cli_agent.handle_update()

        # Verify description updated, title unchanged
        assert task.title == "Original Title"
        assert task.description == "New Description"

    def test_handle_update_both_fields(self, capsys, monkeypatch):
        """Test updating both title and description."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        task = task_manager.add_task("Old Title", "Old Description")

        # Mock user inputs
        inputs = iter(["1", "New Title", "New Description"])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        cli_agent.handle_update()

        assert task.title == "New Title"
        assert task.description == "New Description"

    def test_handle_update_with_invalid_id(self, capsys, monkeypatch):
        """Test updating with invalid ID shows error."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        task_manager.add_task("Task", "Description")

        # Try to update non-existent ID
        inputs = iter(["99", "Title", "Description"])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        cli_agent.handle_update()

        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "does not exist" in captured.out

    def test_handle_update_with_empty_inputs_shows_error(self, capsys, monkeypatch):
        """Test updating with no new values shows error."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        task_manager.add_task("Task", "Description")

        # Provide ID but empty title and description
        inputs = iter(["1", "", ""])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        cli_agent.handle_update()

        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "No updates provided" in captured.out


class TestHandleDelete:
    """Test cases for handle_delete method."""

    def test_handle_delete_removes_task(self, capsys, monkeypatch):
        """Test deleting a task removes it from task list."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task
        task = task_manager.add_task("Task to Delete", "Will be removed")
        assert len(task_manager.tasks) == 1

        # Mock user input: task ID = 1
        monkeypatch.setattr('builtins.input', lambda _: "1")

        # Execute
        cli_agent.handle_delete()

        # Verify task was deleted
        assert len(task_manager.tasks) == 0

        # Verify success message
        captured = capsys.readouterr()
        assert "deleted successfully" in captured.out
        assert "Task to Delete" in captured.out

    def test_handle_delete_with_invalid_id_shows_error(self, capsys, monkeypatch):
        """Test deleting non-existent task shows error."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task (ID will be 1)
        task_manager.add_task("Test Task", "Description")

        # Try to delete task ID 999 (doesn't exist)
        monkeypatch.setattr('builtins.input', lambda _: "999")

        # Execute
        cli_agent.handle_delete()

        # Verify error message
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "does not exist" in captured.out

    def test_handle_delete_with_non_numeric_id_shows_error(self, capsys, monkeypatch):
        """Test deleting with non-numeric ID shows error."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock invalid input
        monkeypatch.setattr('builtins.input', lambda _: "abc")

        # Execute
        cli_agent.handle_delete()

        # Verify error message
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "must be a number" in captured.out

    def test_handle_delete_displays_task_details(self, capsys, monkeypatch):
        """Test that deletion message includes task details."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task with specific details
        task = task_manager.add_task("Important Task", "Critical work")

        # Mock user input
        monkeypatch.setattr('builtins.input', lambda _: "1")

        # Execute
        cli_agent.handle_delete()

        # Verify task details appear in output
        captured = capsys.readouterr()
        assert "Important Task" in captured.out
        assert "Critical work" in captured.out
        assert "✓" in captured.out  # Success indicator

    def test_handle_delete_one_leaves_others(self, capsys, monkeypatch):
        """Test deleting one task doesn't affect others."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add three tasks
        task1 = task_manager.add_task("Task 1", "First")
        task2 = task_manager.add_task("Task 2", "Second")
        task3 = task_manager.add_task("Task 3", "Third")

        assert len(task_manager.tasks) == 3

        # Delete task 2
        monkeypatch.setattr('builtins.input', lambda _: "2")
        cli_agent.handle_delete()

        # Verify only task 2 was deleted
        assert len(task_manager.tasks) == 2
        assert task1 in task_manager.tasks
        assert task2 not in task_manager.tasks
        assert task3 in task_manager.tasks


class TestParseCommand:
    """Test cases for parse_command method."""

    def test_parse_simple_command(self):
        """Test parsing a simple command."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        command = cli_agent.parse_command("view")

        assert command == "view"

    def test_parse_command_with_whitespace(self):
        """Test parsing command with leading/trailing whitespace."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        command = cli_agent.parse_command("  add  ")

        assert command == "add"

    def test_parse_command_case_insensitive(self):
        """Test parsing command is case-insensitive."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        assert cli_agent.parse_command("VIEW") == "view"
        assert cli_agent.parse_command("View") == "view"
        assert cli_agent.parse_command("VieW") == "view"

    def test_parse_command_with_extra_words(self):
        """Test parsing extracts first word only."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        command = cli_agent.parse_command("view some extra words")

        assert command == "view"

    def test_parse_empty_string(self):
        """Test parsing empty string returns empty string."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        command = cli_agent.parse_command("")

        assert command == ""

    def test_parse_whitespace_only(self):
        """Test parsing whitespace-only returns empty string."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        command = cli_agent.parse_command("   ")

        assert command == ""


class TestHandleHelp:
    """Test cases for handle_help method."""

    def test_handle_help_displays_commands(self, capsys):
        """Test that handle_help displays all available commands."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        cli_agent.handle_help()

        captured = capsys.readouterr()
        output = captured.out

        # Check header
        assert "AVAILABLE COMMANDS" in output

        # Check all commands are listed
        assert "view" in output
        assert "add" in output
        assert "complete" in output
        assert "update" in output
        assert "delete" in output
        assert "help" in output
        assert "exit" in output

    def test_handle_help_includes_descriptions(self, capsys):
        """Test that help includes command descriptions."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        cli_agent.handle_help()

        captured = capsys.readouterr()
        output = captured.out

        # Check descriptions are present
        assert "Display all tasks" in output
        assert "Create a new task" in output
        assert "Toggle task completion" in output
        assert "Modify task" in output
        assert "Remove a task" in output

    def test_handle_help_formatting(self, capsys):
        """Test that help output is formatted with separators."""
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        cli_agent.handle_help()

        captured = capsys.readouterr()
        output = captured.out

        # Check for formatting elements (separators)
        assert "=" * 70 in output
