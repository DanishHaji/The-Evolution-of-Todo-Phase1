"""Unit tests for ListFormattingSkill.

Tests formatting methods for task display in CLI.
"""

import pytest
from src.skills.list_formatting import ListFormattingSkill
from src.models.task import Task


class TestFormatStatus:
    """Test cases for format_status method."""

    def test_completed_task_shows_checkmark(self):
        """Test that completed=True returns checkmark."""
        status = ListFormattingSkill.format_status(True)

        assert status == "[✓]"

    def test_incomplete_task_shows_empty_box(self):
        """Test that completed=False returns empty box."""
        status = ListFormattingSkill.format_status(False)

        assert status == "[ ]"


class TestFormatTaskRow:
    """Test cases for format_task_row method."""

    def test_format_incomplete_task(self):
        """Test formatting an incomplete task."""
        task = Task(id=1, title="Test Task", description="Test Description", completed=False)
        row = ListFormattingSkill.format_task_row(task)

        assert "1" in row
        assert "[ ]" in row
        assert "Test Task" in row
        assert "Test Description" in row

    def test_format_completed_task(self):
        """Test formatting a completed task."""
        task = Task(id=5, title="Done Task", description="Finished work", completed=True)
        row = ListFormattingSkill.format_task_row(task)

        assert "5" in row
        assert "[✓]" in row
        assert "Done Task" in row
        assert "Finished work" in row

    def test_format_preserves_task_data(self):
        """Test that all task data appears in formatted row."""
        task = Task(id=42, title="Important", description="Do this now", completed=False)
        row = ListFormattingSkill.format_task_row(task)

        # Check all components present
        assert "42" in row
        assert "Important" in row
        assert "Do this now" in row


class TestFormatTasks:
    """Test cases for format_tasks method."""

    def test_empty_task_list(self):
        """Test formatting empty task list."""
        tasks = []
        output = ListFormattingSkill.format_tasks(tasks)

        assert output == "No tasks found."

    def test_single_task(self):
        """Test formatting a single task."""
        tasks = [Task(id=1, title="Only Task", description="Solo work", completed=False)]
        output = ListFormattingSkill.format_tasks(tasks)

        assert "ID" in output  # Header
        assert "Status" in output
        assert "Title" in output
        assert "Description" in output
        assert "-" in output  # Separator
        assert "Only Task" in output
        assert "Solo work" in output
        assert "[ ]" in output

    def test_multiple_tasks(self):
        """Test formatting multiple tasks."""
        tasks = [
            Task(id=1, title="First", description="First task", completed=False),
            Task(id=2, title="Second", description="Second task", completed=True),
            Task(id=3, title="Third", description="Third task", completed=False)
        ]
        output = ListFormattingSkill.format_tasks(tasks)

        # Check header present
        assert "ID" in output
        assert "Status" in output

        # Check all tasks present
        assert "First" in output
        assert "Second" in output
        assert "Third" in output

        # Check statuses
        assert "[ ]" in output  # Incomplete tasks
        assert "[✓]" in output  # Completed task

    def test_mixed_completion_statuses(self):
        """Test formatting tasks with mixed completion statuses."""
        tasks = [
            Task(id=1, title="Done", description="Completed", completed=True),
            Task(id=2, title="Pending", description="Not done", completed=False)
        ]
        output = ListFormattingSkill.format_tasks(tasks)

        # Count status indicators
        checkmarks = output.count("[✓]")
        empty_boxes = output.count("[ ]")

        assert checkmarks == 1
        assert empty_boxes == 1

    def test_format_includes_header(self):
        """Test that formatted output includes header row."""
        tasks = [Task(id=1, title="Test", description="Desc", completed=False)]
        output = ListFormattingSkill.format_tasks(tasks)

        lines = output.split("\n")

        # First line should be header
        assert "ID" in lines[0]
        assert "Status" in lines[0]
        assert "Title" in lines[0]
        assert "Description" in lines[0]

    def test_format_includes_separator(self):
        """Test that formatted output includes separator line."""
        tasks = [Task(id=1, title="Test", description="Desc", completed=False)]
        output = ListFormattingSkill.format_tasks(tasks)

        lines = output.split("\n")

        # Second line should be separator (dashes)
        assert all(c == "-" for c in lines[1])
