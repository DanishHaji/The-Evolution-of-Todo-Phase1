"""TaskManagerAgent for CLI Todo Application.

This module provides the core task management functionality including
CRUD operations for tasks stored in memory.
"""

from src.models.task import Task


class TaskManagerAgent:
    """Agent responsible for managing tasks.

    Handles all CRUD operations on tasks with in-memory storage.
    Tasks are stored in a list and assigned sequential IDs.
    """

    def __init__(self):
        """Initialize TaskManagerAgent with empty task list.

        Attributes:
            tasks: List of Task objects (in-memory storage)
            next_id: Counter for auto-incrementing task IDs
        """
        self.tasks: list[Task] = []
        self.next_id: int = 1

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all Task objects in the task list.
            Returns empty list if no tasks exist.
        """
        return self.tasks

    def add_task(self, title: str, description: str) -> Task:
        """Create and add a new task to the task list.

        Args:
            title: Task title (must be non-empty)
            description: Task description (must be non-empty)

        Returns:
            The newly created Task object

        Note:
            Task ID is auto-assigned sequentially using next_id counter.
            Task completion status defaults to False.
        """
        # Create new task with auto-incremented ID
        new_task = Task(
            id=self.next_id,
            title=title,
            description=description,
            completed=False
        )

        # Add to task list
        self.tasks.append(new_task)

        # Increment ID counter for next task
        self.next_id += 1

        return new_task

    def toggle_complete(self, task_id: int) -> Task:
        """Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            The updated Task object

        Raises:
            ValueError: If task with given ID does not exist
        """
        # Find task by ID
        task = next((t for t in self.tasks if t.id == task_id), None)

        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist")

        # Toggle completed status
        task.completed = not task.completed

        return task

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """Update task title and/or description.

        Args:
            task_id: ID of the task to update
            title: New title (optional, keeps existing if None)
            description: New description (optional, keeps existing if None)

        Returns:
            The updated Task object

        Raises:
            ValueError: If task with given ID does not exist
        """
        # Find task by ID
        task = next((t for t in self.tasks if t.id == task_id), None)

        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist")

        # Update title if provided
        if title is not None:
            task.title = title

        # Update description if provided
        if description is not None:
            task.description = description

        return task

    def delete_task(self, task_id: int) -> Task:
        """Delete a task from the task list.

        Args:
            task_id: ID of the task to delete

        Returns:
            The deleted Task object

        Raises:
            ValueError: If task with given ID does not exist
        """
        # Find task by ID
        task = next((t for t in self.tasks if t.id == task_id), None)

        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist")

        # Remove task from list
        self.tasks.remove(task)

        return task
