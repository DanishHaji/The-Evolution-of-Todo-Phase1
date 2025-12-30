"""Unit tests for TaskManagerAgent.

Tests the TaskManagerAgent initialization and task management operations.
"""

import pytest
from src.agents.task_manager import TaskManagerAgent
from src.models.task import Task


class TestTaskManagerInit:
    """Test cases for TaskManagerAgent initialization."""

    def test_init_creates_empty_tasks_list(self):
        """Test that initialization creates empty tasks list."""
        manager = TaskManagerAgent()

        assert manager.tasks == []
        assert isinstance(manager.tasks, list)

    def test_init_sets_next_id_to_one(self):
        """Test that initialization sets next_id to 1."""
        manager = TaskManagerAgent()

        assert manager.next_id == 1
        assert isinstance(manager.next_id, int)

    def test_multiple_instances_are_independent(self):
        """Test that multiple TaskManagerAgent instances are independent."""
        manager1 = TaskManagerAgent()
        manager2 = TaskManagerAgent()

        # Both should start with empty lists
        assert manager1.tasks == []
        assert manager2.tasks == []

        # They should be different objects
        assert manager1 is not manager2
        assert manager1.tasks is not manager2.tasks


class TestAddTask:
    """Test cases for add_task method."""

    def test_add_task_creates_new_task(self):
        """Test that add_task creates and returns a Task object."""
        manager = TaskManagerAgent()
        task = manager.add_task("Test Task", "Test Description")

        assert isinstance(task, Task)
        assert task.title == "Test Task"
        assert task.description == "Test Description"

    def test_add_task_assigns_sequential_id(self):
        """Test that add_task assigns sequential IDs starting from 1."""
        manager = TaskManagerAgent()

        task1 = manager.add_task("First", "First task")
        task2 = manager.add_task("Second", "Second task")
        task3 = manager.add_task("Third", "Third task")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_increments_next_id(self):
        """Test that add_task increments next_id counter."""
        manager = TaskManagerAgent()

        assert manager.next_id == 1
        manager.add_task("Task 1", "Description 1")
        assert manager.next_id == 2
        manager.add_task("Task 2", "Description 2")
        assert manager.next_id == 3

    def test_add_task_appends_to_task_list(self):
        """Test that add_task adds task to tasks list."""
        manager = TaskManagerAgent()

        assert len(manager.tasks) == 0

        task1 = manager.add_task("Task 1", "Description 1")
        assert len(manager.tasks) == 1
        assert manager.tasks[0] is task1

        task2 = manager.add_task("Task 2", "Description 2")
        assert len(manager.tasks) == 2
        assert manager.tasks[1] is task2

    def test_add_task_sets_completed_to_false(self):
        """Test that new tasks default to completed=False."""
        manager = TaskManagerAgent()
        task = manager.add_task("Test", "Description")

        assert task.completed is False

    def test_add_task_preserves_title_and_description(self):
        """Test that add_task preserves exact title and description."""
        manager = TaskManagerAgent()

        title = "Buy groceries with special chars: @#$%"
        description = "Milk, eggs, bread - don't forget!"

        task = manager.add_task(title, description)

        assert task.title == title
        assert task.description == description

    def test_add_multiple_tasks_maintains_order(self):
        """Test that multiple tasks are stored in order added."""
        manager = TaskManagerAgent()

        task1 = manager.add_task("First", "1st")
        task2 = manager.add_task("Second", "2nd")
        task3 = manager.add_task("Third", "3rd")

        assert manager.tasks == [task1, task2, task3]


class TestToggleComplete:
    """Test cases for toggle_complete method."""

    def test_toggle_incomplete_to_complete(self):
        """Test toggling an incomplete task to complete."""
        manager = TaskManagerAgent()
        task = manager.add_task("Test Task", "Description")

        assert task.completed is False

        result = manager.toggle_complete(task.id)

        assert result.completed is True
        assert result is task  # Same object

    def test_toggle_complete_to_incomplete(self):
        """Test toggling a complete task back to incomplete."""
        manager = TaskManagerAgent()
        task = manager.add_task("Test Task", "Description")
        task.completed = True

        result = manager.toggle_complete(task.id)

        assert result.completed is False

    def test_toggle_multiple_times(self):
        """Test toggling a task multiple times."""
        manager = TaskManagerAgent()
        task = manager.add_task("Test Task", "Description")

        # First toggle: False -> True
        manager.toggle_complete(task.id)
        assert task.completed is True

        # Second toggle: True -> False
        manager.toggle_complete(task.id)
        assert task.completed is False

        # Third toggle: False -> True
        manager.toggle_complete(task.id)
        assert task.completed is True

    def test_toggle_nonexistent_task_raises_error(self):
        """Test that toggling non-existent task raises ValueError."""
        manager = TaskManagerAgent()

        with pytest.raises(ValueError) as exc_info:
            manager.toggle_complete(999)

        assert "does not exist" in str(exc_info.value)
        assert "999" in str(exc_info.value)

    def test_toggle_returns_updated_task(self):
        """Test that toggle_complete returns the updated task."""
        manager = TaskManagerAgent()
        task = manager.add_task("Test Task", "Description")

        returned_task = manager.toggle_complete(task.id)

        assert returned_task is task
        assert returned_task.id == task.id
        assert returned_task.completed is True

    def test_toggle_specific_task_among_many(self):
        """Test toggling a specific task when multiple tasks exist."""
        manager = TaskManagerAgent()

        task1 = manager.add_task("Task 1", "First")
        task2 = manager.add_task("Task 2", "Second")
        task3 = manager.add_task("Task 3", "Third")

        # Toggle only task2
        manager.toggle_complete(task2.id)

        # Verify only task2 is completed
        assert task1.completed is False
        assert task2.completed is True
        assert task3.completed is False


class TestUpdateTask:
    """Test cases for update_task method."""

    def test_update_title_only(self):
        """Test updating only the title."""
        manager = TaskManagerAgent()
        task = manager.add_task("Old Title", "Original Description")

        updated_task = manager.update_task(task.id, title="New Title")

        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"
        assert updated_task is task  # Same object

    def test_update_description_only(self):
        """Test updating only the description."""
        manager = TaskManagerAgent()
        task = manager.add_task("Original Title", "Old Description")

        updated_task = manager.update_task(task.id, description="New Description")

        assert updated_task.title == "Original Title"
        assert updated_task.description == "New Description"

    def test_update_both_title_and_description(self):
        """Test updating both title and description."""
        manager = TaskManagerAgent()
        task = manager.add_task("Old Title", "Old Description")

        updated_task = manager.update_task(task.id, title="New Title", description="New Description")

        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_preserves_completed_status(self):
        """Test that updating doesn't change completion status."""
        manager = TaskManagerAgent()
        task = manager.add_task("Title", "Description")
        task.completed = True

        manager.update_task(task.id, title="Updated Title")

        assert task.completed is True  # Still completed

    def test_update_preserves_id(self):
        """Test that updating doesn't change task ID."""
        manager = TaskManagerAgent()
        task = manager.add_task("Title", "Description")
        original_id = task.id

        manager.update_task(task.id, title="New Title")

        assert task.id == original_id

    def test_update_nonexistent_task_raises_error(self):
        """Test updating non-existent task raises ValueError."""
        manager = TaskManagerAgent()

        with pytest.raises(ValueError) as exc_info:
            manager.update_task(999, title="New Title")

        assert "does not exist" in str(exc_info.value)
        assert "999" in str(exc_info.value)

    def test_update_with_no_parameters_keeps_original(self):
        """Test calling update with no title/description keeps original values."""
        manager = TaskManagerAgent()
        task = manager.add_task("Original", "Description")

        updated_task = manager.update_task(task.id)

        assert updated_task.title == "Original"
        assert updated_task.description == "Description"


class TestDeleteTask:
    """Test cases for delete_task method."""

    def test_delete_existing_task(self):
        """Test deleting an existing task removes it from list."""
        manager = TaskManagerAgent()
        task = manager.add_task("Task to Delete", "Will be removed")

        assert len(manager.tasks) == 1

        deleted_task = manager.delete_task(task.id)

        assert len(manager.tasks) == 0
        assert deleted_task is task

    def test_delete_returns_deleted_task(self):
        """Test that delete_task returns the deleted task object."""
        manager = TaskManagerAgent()
        task = manager.add_task("Task", "Description")

        returned_task = manager.delete_task(task.id)

        assert returned_task is task
        assert returned_task.id == task.id
        assert returned_task.title == "Task"

    def test_delete_nonexistent_task_raises_error(self):
        """Test deleting non-existent task raises ValueError."""
        manager = TaskManagerAgent()

        with pytest.raises(ValueError) as exc_info:
            manager.delete_task(999)

        assert "does not exist" in str(exc_info.value)
        assert "999" in str(exc_info.value)

    def test_delete_one_task_leaves_others(self):
        """Test deleting one task doesn't affect other tasks."""
        manager = TaskManagerAgent()
        task1 = manager.add_task("Task 1", "First")
        task2 = manager.add_task("Task 2", "Second")
        task3 = manager.add_task("Task 3", "Third")

        assert len(manager.tasks) == 3

        # Delete middle task
        manager.delete_task(task2.id)

        assert len(manager.tasks) == 2
        assert task1 in manager.tasks
        assert task2 not in manager.tasks
        assert task3 in manager.tasks

    def test_delete_first_task(self):
        """Test deleting the first task in list."""
        manager = TaskManagerAgent()
        task1 = manager.add_task("First", "Description")
        task2 = manager.add_task("Second", "Description")

        manager.delete_task(task1.id)

        assert len(manager.tasks) == 1
        assert task1 not in manager.tasks
        assert task2 in manager.tasks

    def test_delete_last_task(self):
        """Test deleting the last task in list."""
        manager = TaskManagerAgent()
        task1 = manager.add_task("First", "Description")
        task2 = manager.add_task("Last", "Description")

        manager.delete_task(task2.id)

        assert len(manager.tasks) == 1
        assert task1 in manager.tasks
        assert task2 not in manager.tasks

    def test_delete_only_task(self):
        """Test deleting when only one task exists."""
        manager = TaskManagerAgent()
        task = manager.add_task("Only Task", "Description")

        assert len(manager.tasks) == 1

        manager.delete_task(task.id)

        assert len(manager.tasks) == 0
        assert manager.tasks == []
