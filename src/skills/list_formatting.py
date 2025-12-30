"""ListFormattingSkill for CLI Todo Application.

This module provides formatting utilities for displaying tasks
in a readable CLI format with status indicators.
"""

from src.models.task import Task


class ListFormattingSkill:
    """Skill for formatting task lists for CLI display.

    Provides static methods for converting task data into
    human-readable console output.
    """

    @staticmethod
    def format_status(completed: bool) -> str:
        """Format task completion status as visual indicator.

        Args:
            completed: Task completion status

        Returns:
            "[✓]" if completed is True
            "[ ]" if completed is False
        """
        return "[✓]" if completed else "[ ]"

    @staticmethod
    def format_task_row(task: Task) -> str:
        """Format a single task as a table row.

        Args:
            task: Task object to format

        Returns:
            Formatted string with ID, status, title, and description
            Example: "1  [✓]  Task Title         Task Description"
        """
        status = ListFormattingSkill.format_status(task.completed)
        # Format: ID (3 chars) | Status (5 chars) | Title (20 chars) | Description
        return f"{task.id:<3}  {status}  {task.title:<20}  {task.description}"

    @staticmethod
    def format_tasks(tasks: list[Task]) -> str:
        """Format a list of tasks for display.

        Args:
            tasks: List of Task objects to format

        Returns:
            Formatted string with header and all tasks,
            or "No tasks found." if list is empty
        """
        if not tasks:
            return "No tasks found."

        # Header
        header = f"{'ID':<3}  {'Status':<5}  {'Title':<20}  Description"
        separator = "-" * 70

        # Format all tasks
        task_rows = [ListFormattingSkill.format_task_row(task) for task in tasks]

        # Combine all parts
        return f"{header}\n{separator}\n" + "\n".join(task_rows)
