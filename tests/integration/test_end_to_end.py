"""End-to-end integration tests for CLI Todo Application.

Tests complete user workflows through the application,
simulating real user interactions.
"""

import pytest
from src.agents.task_manager import TaskManagerAgent
from src.agents.validation import ValidationAgent
from src.agents.cli_interaction import CLIInteractionAgent
from src.models.task import Task


class TestViewTasksIntegration:
    """Integration tests for viewing tasks."""

    def test_view_empty_task_list(self, capsys):
        """Test viewing tasks when no tasks exist.

        Simulates: User launches app → types 'view' → sees 'No tasks found.'
        """
        # Setup: Create agents as they would be in main app
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Execute: User runs view command
        cli_agent.handle_view()

        # Verify: "No tasks found" message appears
        captured = capsys.readouterr()
        assert "No tasks found" in captured.out

    def test_view_multiple_tasks_with_mixed_statuses(self, capsys):
        """Test viewing task list with multiple tasks in different states.

        Simulates: User has added several tasks → types 'view' → sees formatted list
        """
        # Setup: Create agents and populate with tasks
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add tasks to simulate existing data
        task1 = Task(id=1, title="Buy groceries", description="Milk, eggs, bread", completed=False)
        task2 = Task(id=2, title="Finish report", description="Q4 financial report", completed=True)
        task3 = Task(id=3, title="Call dentist", description="Schedule checkup", completed=False)

        task_manager.tasks.extend([task1, task2, task3])
        task_manager.next_id = 4  # Update counter

        # Execute: User runs view command
        cli_agent.handle_view()

        # Verify: All tasks appear with correct formatting
        captured = capsys.readouterr()

        # Check header is present
        assert "ID" in captured.out
        assert "Status" in captured.out
        assert "Title" in captured.out
        assert "Description" in captured.out

        # Check all task content appears
        assert "Buy groceries" in captured.out
        assert "Milk, eggs, bread" in captured.out
        assert "Finish report" in captured.out
        assert "Q4 financial report" in captured.out
        assert "Call dentist" in captured.out
        assert "Schedule checkup" in captured.out

        # Check status indicators
        assert "[ ]" in captured.out  # Incomplete tasks (2 of them)
        assert "[✓]" in captured.out  # Completed task (1 of them)

        # Verify count of status indicators
        incomplete_count = captured.out.count("[ ]")
        completed_count = captured.out.count("[✓]")

        assert incomplete_count == 2
        assert completed_count == 1

    def test_view_task_list_maintains_task_order(self, capsys):
        """Test that view displays tasks in the order they were added.

        Simulates: User adds tasks in specific order → views list → sees same order
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add tasks in specific order
        task_a = Task(id=1, title="First Task", description="Added first", completed=False)
        task_b = Task(id=2, title="Second Task", description="Added second", completed=False)
        task_c = Task(id=3, title="Third Task", description="Added third", completed=False)

        task_manager.tasks.extend([task_a, task_b, task_c])

        # Execute
        cli_agent.handle_view()

        # Verify order is maintained
        captured = capsys.readouterr()
        output = captured.out

        # Find positions of task titles in output
        first_pos = output.find("First Task")
        second_pos = output.find("Second Task")
        third_pos = output.find("Third Task")

        # All should be found
        assert first_pos != -1
        assert second_pos != -1
        assert third_pos != -1

        # Order should be preserved
        assert first_pos < second_pos < third_pos


class TestAddTaskIntegration:
    """Integration tests for adding tasks."""

    def test_add_task_with_valid_inputs(self, capsys, monkeypatch):
        """Test adding a task with valid title and description.

        Simulates: User launches app → types 'add' → enters valid inputs → task is created
        """
        # Setup: Create agents as they would be in main app
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock user inputs
        inputs = iter(["Buy milk", "Get 2 gallons from store"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs))

        # Execute: User runs add command
        cli_agent.handle_add()

        # Verify: Task was created successfully
        assert len(task_manager.tasks) == 1
        task = task_manager.tasks[0]
        assert task.id == 1
        assert task.title == "Buy milk"
        assert task.description == "Get 2 gallons from store"
        assert task.completed is False

        # Verify success message displayed
        captured = capsys.readouterr()
        assert "Task created successfully" in captured.out
        assert "ID: 1" in captured.out

    def test_add_task_with_empty_title_shows_validation_error(self, capsys, monkeypatch):
        """Test adding task with empty title shows error.

        Simulates: User types 'add' → enters empty title → sees error message
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock empty title
        inputs = iter(["", "Valid description"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs))

        # Execute
        cli_agent.handle_add()

        # Verify: No task was created
        assert len(task_manager.tasks) == 0

        # Verify: Error message displayed
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert ("empty" in captured.out.lower() or "whitespace" in captured.out.lower())

    def test_add_task_with_empty_description_shows_validation_error(self, capsys, monkeypatch):
        """Test adding task with empty description shows error.

        Simulates: User types 'add' → enters title → enters empty description → sees error
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Mock valid title but empty description
        inputs = iter(["Valid Title", ""])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs))

        # Execute
        cli_agent.handle_add()

        # Verify: No task created
        assert len(task_manager.tasks) == 0

        # Verify: Error message displayed
        captured = capsys.readouterr()
        assert "Error" in captured.out

    def test_sequential_id_assignment(self, capsys, monkeypatch):
        """Test that tasks get sequential IDs when added.

        Simulates: User adds multiple tasks → each gets next sequential ID
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add first task
        inputs1 = iter(["Task 1", "First task"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs1))
        cli_agent.handle_add()

        # Add second task
        inputs2 = iter(["Task 2", "Second task"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs2))
        cli_agent.handle_add()

        # Add third task
        inputs3 = iter(["Task 3", "Third task"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs3))
        cli_agent.handle_add()

        # Verify: Sequential ID assignment
        assert len(task_manager.tasks) == 3
        assert task_manager.tasks[0].id == 1
        assert task_manager.tasks[1].id == 2
        assert task_manager.tasks[2].id == 3

        # Verify: Next ID counter updated
        assert task_manager.next_id == 4

    def test_add_then_view_workflow(self, capsys, monkeypatch):
        """Test complete workflow: add tasks then view them.

        Simulates: User adds tasks → views list → sees newly added tasks
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add two tasks
        inputs1 = iter(["Write code", "Implement feature X"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs1))
        cli_agent.handle_add()

        inputs2 = iter(["Write tests", "Test feature X"])
        monkeypatch.setattr('builtins.input', lambda _: next(inputs2))
        cli_agent.handle_add()

        # View tasks
        cli_agent.handle_view()

        # Verify: Both tasks appear in view
        captured = capsys.readouterr()
        assert "Write code" in captured.out
        assert "Implement feature X" in captured.out
        assert "Write tests" in captured.out
        assert "Test feature X" in captured.out

        # Verify: Status indicators show incomplete
        assert "[ ]" in captured.out


class TestCompleteTaskIntegration:
    """Integration tests for toggling task completion."""

    def test_mark_incomplete_task_as_complete(self, capsys, monkeypatch):
        """Test marking an incomplete task as complete.

        Simulates: User adds task → marks it complete → status changes to [✓]
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task
        task = task_manager.add_task("Finish report", "Complete Q4 analysis")
        assert task.completed is False

        # Mock user input for complete command
        monkeypatch.setattr('builtins.input', lambda _: "1")

        # Execute: Mark task complete
        cli_agent.handle_complete()

        # Verify: Task is marked complete
        assert task.completed is True

        # Verify: Success message displayed
        captured = capsys.readouterr()
        assert "marked as completed" in captured.out
        assert "[✓]" in captured.out

    def test_mark_complete_task_as_incomplete(self, capsys, monkeypatch):
        """Test toggling a complete task back to incomplete.

        Simulates: User has completed task → unchecks it → status changes to [ ]
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a completed task
        task = task_manager.add_task("Buy groceries", "Milk and eggs")
        task.completed = True

        # Mock user input
        monkeypatch.setattr('builtins.input', lambda _: "1")

        # Execute: Toggle to incomplete
        cli_agent.handle_complete()

        # Verify: Task is now incomplete
        assert task.completed is False

        # Verify: Success message displayed
        captured = capsys.readouterr()
        assert "marked as incomplete" in captured.out
        assert "[ ]" in captured.out

    def test_complete_with_invalid_id_shows_error(self, capsys, monkeypatch):
        """Test attempting to complete non-existent task shows error.

        Simulates: User enters invalid ID → sees error message
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add one task (ID = 1)
        task_manager.add_task("Task 1", "Description")

        # Try to complete task ID 99 (doesn't exist)
        monkeypatch.setattr('builtins.input', lambda _: "99")

        # Execute
        cli_agent.handle_complete()

        # Verify: Error message displayed
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "does not exist" in captured.out

    def test_complete_then_view_shows_updated_status(self, capsys, monkeypatch):
        """Test that completing a task reflects in view command.

        Simulates: User adds tasks → completes some → views list → sees correct statuses
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add three tasks
        task1 = task_manager.add_task("Task 1", "First task")
        task2 = task_manager.add_task("Task 2", "Second task")
        task3 = task_manager.add_task("Task 3", "Third task")

        # Complete task 2
        monkeypatch.setattr('builtins.input', lambda _: "2")
        cli_agent.handle_complete()

        # Clear the complete command output
        capsys.readouterr()

        # View all tasks
        cli_agent.handle_view()

        # Verify: View shows correct completion statuses
        captured = capsys.readouterr()
        output_lines = captured.out

        # Should have 2 incomplete [ ] and 1 completed [✓] in the view output
        assert output_lines.count("[ ]") == 2
        assert output_lines.count("[✓]") == 1

        # All task titles should appear
        assert "Task 1" in output_lines
        assert "Task 2" in output_lines
        assert "Task 3" in output_lines


class TestUpdateTaskIntegration:
    """Integration tests for updating tasks."""

    def test_update_title_only(self, capsys, monkeypatch):
        """Test updating only the title of a task.

        Simulates: User adds task → updates title → description unchanged
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task
        task = task_manager.add_task("Old Title", "Original Description")

        # Mock user inputs: ID=1, new title, empty description (keep current)
        inputs = iter(["1", "New Title", ""])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        # Execute: Update task
        cli_agent.handle_update()

        # Verify: Title updated, description unchanged
        assert task.title == "New Title"
        assert task.description == "Original Description"

        # Verify: Success message displayed
        captured = capsys.readouterr()
        assert "updated successfully" in captured.out
        assert "New Title" in captured.out

    def test_update_description_only(self, capsys, monkeypatch):
        """Test updating only the description of a task.

        Simulates: User adds task → updates description → title unchanged
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task
        task = task_manager.add_task("Original Title", "Old Description")

        # Mock user inputs: ID=1, empty title (keep current), new description
        inputs = iter(["1", "", "New Description"])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        # Execute: Update task
        cli_agent.handle_update()

        # Verify: Description updated, title unchanged
        assert task.title == "Original Title"
        assert task.description == "New Description"

        # Verify: Success message displayed
        captured = capsys.readouterr()
        assert "updated successfully" in captured.out
        assert "New Description" in captured.out

    def test_update_both_title_and_description(self, capsys, monkeypatch):
        """Test updating both title and description.

        Simulates: User adds task → updates both fields → both changed
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task
        task = task_manager.add_task("Old Title", "Old Description")

        # Mock user inputs: ID=1, new title, new description
        inputs = iter(["1", "New Title", "New Description"])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        # Execute: Update task
        cli_agent.handle_update()

        # Verify: Both fields updated
        assert task.title == "New Title"
        assert task.description == "New Description"

        # Verify: Success message displayed
        captured = capsys.readouterr()
        assert "updated successfully" in captured.out
        assert "New Title" in captured.out
        assert "New Description" in captured.out

    def test_update_with_invalid_id_shows_error(self, capsys, monkeypatch):
        """Test updating with invalid ID shows error message.

        Simulates: User enters non-existent ID → sees error
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task (ID will be 1)
        task_manager.add_task("Task", "Description")

        # Try to update task ID 99 (doesn't exist)
        inputs = iter(["99", "New Title", "New Description"])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))

        # Execute
        cli_agent.handle_update()

        # Verify: Error message displayed
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "does not exist" in captured.out

    def test_update_then_view_shows_changes(self, capsys, monkeypatch):
        """Test that updating a task reflects in view command.

        Simulates: User adds tasks → updates one → views list → sees updated values
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add three tasks
        task1 = task_manager.add_task("Task 1", "Description 1")
        task2 = task_manager.add_task("Task 2", "Description 2")
        task3 = task_manager.add_task("Task 3", "Description 3")

        # Update task 2 (both title and description)
        inputs = iter(["2", "Updated Task 2", "Updated Description 2"])
        monkeypatch.setattr('builtins.input', lambda _="": next(inputs))
        cli_agent.handle_update()

        # Clear the update command output
        capsys.readouterr()

        # View all tasks
        cli_agent.handle_view()

        # Verify: View shows updated values
        captured = capsys.readouterr()
        output = captured.out

        # Updated task 2 should show new values
        assert "Updated Task 2" in output
        assert "Updated Description 2" in output

        # Other tasks should remain unchanged
        assert "Task 1" in output
        assert "Description 1" in output
        assert "Task 3" in output
        assert "Description 3" in output

        # Verify original values are NOT standalone (they're part of "Updated Task 2")
        # Count occurrences - "Task 2" appears once as part of "Updated Task 2"
        # "Description 2" appears once as part of "Updated Description 2"
        assert output.count("Updated Task 2") == 1
        assert output.count("Updated Description 2") == 1


class TestDeleteTaskIntegration:
    """Integration tests for deleting tasks."""

    def test_delete_existing_task(self, capsys, monkeypatch):
        """Test deleting an existing task removes it from list.

        Simulates: User adds task → deletes it → task removed
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add a task
        task = task_manager.add_task("Task to Delete", "Will be removed")
        assert len(task_manager.tasks) == 1

        # Mock user input for delete command
        monkeypatch.setattr('builtins.input', lambda _: "1")

        # Execute: Delete task
        cli_agent.handle_delete()

        # Verify: Task is deleted
        assert len(task_manager.tasks) == 0

        # Verify: Success message displayed
        captured = capsys.readouterr()
        assert "deleted successfully" in captured.out
        assert "Task to Delete" in captured.out
        assert "✓" in captured.out

    def test_delete_with_invalid_id_shows_error(self, capsys, monkeypatch):
        """Test attempting to delete non-existent task shows error.

        Simulates: User enters invalid ID → sees error message
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add one task (ID = 1)
        task_manager.add_task("Task 1", "Description")

        # Try to delete task ID 99 (doesn't exist)
        monkeypatch.setattr('builtins.input', lambda _: "99")

        # Execute
        cli_agent.handle_delete()

        # Verify: Error message displayed
        captured = capsys.readouterr()
        assert "Error" in captured.out
        assert "does not exist" in captured.out

        # Verify: Task still exists
        assert len(task_manager.tasks) == 1

    def test_delete_then_view_shows_task_removed(self, capsys, monkeypatch):
        """Test that deleting a task reflects in view command.

        Simulates: User adds tasks → deletes one → views list → deleted task not shown
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add three tasks
        task1 = task_manager.add_task("Task 1", "Description 1")
        task2 = task_manager.add_task("Task 2", "Description 2")
        task3 = task_manager.add_task("Task 3", "Description 3")

        # Delete task 2
        monkeypatch.setattr('builtins.input', lambda _: "2")
        cli_agent.handle_delete()

        # Clear the delete command output
        capsys.readouterr()

        # View all tasks
        cli_agent.handle_view()

        # Verify: View shows only remaining tasks
        captured = capsys.readouterr()
        output = captured.out

        # Task 1 and Task 3 should still appear
        assert "Task 1" in output
        assert "Description 1" in output
        assert "Task 3" in output
        assert "Description 3" in output

        # Task 2 should NOT appear
        assert "Task 2" not in output
        assert "Description 2" not in output

    def test_delete_one_task_others_remain(self, capsys, monkeypatch):
        """Test deleting one task doesn't affect other tasks.

        Simulates: User has multiple tasks → deletes middle one → others unchanged
        """
        # Setup
        task_manager = TaskManagerAgent()
        validation_agent = ValidationAgent()
        cli_agent = CLIInteractionAgent(task_manager, validation_agent)

        # Add three tasks
        task1 = task_manager.add_task("First", "Description 1")
        task2 = task_manager.add_task("Second", "Description 2")
        task3 = task_manager.add_task("Third", "Description 3")

        assert len(task_manager.tasks) == 3

        # Delete middle task
        monkeypatch.setattr('builtins.input', lambda _: "2")
        cli_agent.handle_delete()

        # Verify: Only task 2 was deleted
        assert len(task_manager.tasks) == 2
        assert task1 in task_manager.tasks
        assert task2 not in task_manager.tasks
        assert task3 in task_manager.tasks

        # Verify: Remaining tasks are intact
        assert task1.title == "First"
        assert task1.description == "Description 1"
        assert task3.title == "Third"
        assert task3.description == "Description 3"
