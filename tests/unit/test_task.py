"""Unit tests for Task model.

Tests the Task dataclass to ensure proper initialization,
field types, and default values.
"""

import pytest
from src.models.task import Task


class TestTaskModel:
    """Test cases for Task dataclass."""

    def test_task_creation_with_all_fields(self):
        """Test creating a task with all fields specified."""
        task = Task(
            id=1,
            title="Test Task",
            description="Test Description",
            completed=True
        )

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is True

    def test_task_creation_with_default_completed(self):
        """Test creating a task with default completed=False."""
        task = Task(
            id=2,
            title="Incomplete Task",
            description="This task is not completed"
        )

        assert task.id == 2
        assert task.title == "Incomplete Task"
        assert task.description == "This task is not completed"
        assert task.completed is False

    def test_task_fields_are_accessible(self):
        """Test that all task fields are accessible."""
        task = Task(id=3, title="Accessible", description="Fields test")

        # Should be able to access all fields
        assert hasattr(task, 'id')
        assert hasattr(task, 'title')
        assert hasattr(task, 'description')
        assert hasattr(task, 'completed')

    def test_task_fields_are_mutable(self):
        """Test that task fields can be modified."""
        task = Task(id=4, title="Original", description="Original desc")

        # Modify fields
        task.title = "Modified"
        task.description = "Modified desc"
        task.completed = True

        assert task.title == "Modified"
        assert task.description == "Modified desc"
        assert task.completed is True

    def test_task_equality(self):
        """Test that two tasks with same values are equal."""
        task1 = Task(id=5, title="Same", description="Same desc", completed=False)
        task2 = Task(id=5, title="Same", description="Same desc", completed=False)

        assert task1 == task2

    def test_task_inequality(self):
        """Test that tasks with different values are not equal."""
        task1 = Task(id=6, title="Task 1", description="Desc 1")
        task2 = Task(id=7, title="Task 2", description="Desc 2")

        assert task1 != task2

    def test_task_string_representation(self):
        """Test that task has a string representation."""
        task = Task(id=8, title="Repr Test", description="Test repr")

        # Dataclass provides automatic __repr__
        repr_str = repr(task)
        assert "Task" in repr_str
        assert "id=8" in repr_str
        assert "title='Repr Test'" in repr_str
