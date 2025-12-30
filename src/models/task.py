"""Task data model for CLI Todo Application.

This module defines the Task dataclass that represents a single todo item
with an ID, title, description, and completion status.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique identifier for the task (auto-assigned)
        title: Task title (required, non-empty)
        description: Task description (required, non-empty)
        completed: Completion status (default: False)
    """
    id: int
    title: str
    description: str
    completed: bool = False
