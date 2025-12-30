"""ValidationAgent for CLI Todo Application.

This module provides input validation for task operations,
ensuring data integrity before task manipulation.
"""

from typing import Optional


class ValidationAgent:
    """Agent responsible for validating user inputs.

    All validation methods return (bool, str) tuples where:
    - First element: True if valid, False if invalid
    - Second element: Empty string if valid, error message if invalid
    """

    @staticmethod
    def validate_title(title: Optional[str]) -> tuple[bool, str]:
        """Validate task title.

        Args:
            title: The task title to validate

        Returns:
            Tuple of (is_valid, error_message)
            - (True, "") if valid
            - (False, error_message) if invalid

        Validation Rules:
            - Title must not be None
            - Title must not be empty string
            - Title must not be only whitespace
        """
        if title is None:
            return (False, "Title cannot be None")

        if not isinstance(title, str):
            return (False, "Title must be a string")

        if not title.strip():
            return (False, "Title cannot be empty or whitespace")

        return (True, "")

    @staticmethod
    def validate_description(description: Optional[str]) -> tuple[bool, str]:
        """Validate task description.

        Args:
            description: The task description to validate

        Returns:
            Tuple of (is_valid, error_message)
            - (True, "") if valid
            - (False, error_message) if invalid

        Validation Rules:
            - Description must not be None
            - Description must not be empty string
            - Description must not be only whitespace
        """
        if description is None:
            return (False, "Description cannot be None")

        if not isinstance(description, str):
            return (False, "Description must be a string")

        if not description.strip():
            return (False, "Description cannot be empty or whitespace")

        return (True, "")

    @staticmethod
    def validate_task_id(task_id: Optional[int], existing_ids: list[int]) -> tuple[bool, str]:
        """Validate task ID.

        Args:
            task_id: The task ID to validate
            existing_ids: List of existing task IDs to check against

        Returns:
            Tuple of (is_valid, error_message)
            - (True, "") if valid
            - (False, error_message) if invalid

        Validation Rules:
            - Task ID must not be None
            - Task ID must be an integer
            - Task ID must exist in existing_ids list
        """
        if task_id is None:
            return (False, "Task ID cannot be None")

        if not isinstance(task_id, int):
            return (False, "Task ID must be an integer")

        if task_id not in existing_ids:
            return (False, f"Task with ID {task_id} does not exist")

        return (True, "")
