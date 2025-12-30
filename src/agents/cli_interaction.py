"""CLIInteractionAgent for CLI Todo Application.

This module handles all user interaction through the command-line interface,
including command parsing, input/output, and the main REPL loop.
"""

from src.agents.task_manager import TaskManagerAgent
from src.agents.validation import ValidationAgent
from src.skills.list_formatting import ListFormattingSkill


class CLIInteractionAgent:
    """Agent responsible for CLI interaction and user communication.

    Manages the REPL loop, command routing, and all user input/output.
    """

    def __init__(self, task_manager: TaskManagerAgent, validation_agent: ValidationAgent):
        """Initialize CLIInteractionAgent.

        Args:
            task_manager: TaskManagerAgent instance for task operations
            validation_agent: ValidationAgent instance for input validation
        """
        self.task_manager = task_manager
        self.validation_agent = validation_agent

        # Command mapping dictionary for REPL routing
        self.commands = {
            'view': self.handle_view,
            'add': self.handle_add,
            'complete': self.handle_complete,
            'update': self.handle_update,
            'delete': self.handle_delete,
            'help': self.handle_help,
            'exit': self.handle_exit,
        }

    def display_welcome(self):
        """Display welcome message to user."""
        print("\n" + "=" * 70)
        print("  CLI TODO APPLICATION".center(70))
        print("=" * 70)
        print("\nWelcome! Type 'help' for available commands or 'exit' to quit.\n")

    def display_error(self, message: str):
        """Display error message to user.

        Args:
            message: Error message to display
        """
        print(f"\n[X] Error: {message}\n")

    def handle_view(self):
        """Handle the 'view' command to display all tasks.

        Retrieves all tasks from TaskManager and displays them
        using ListFormattingSkill.
        """
        tasks = self.task_manager.get_all_tasks()
        formatted_output = ListFormattingSkill.format_tasks(tasks)
        print(f"\n{formatted_output}\n")

    def handle_add(self):
        """Handle the 'add' command to create a new task.

        Prompts user for task title and description, validates inputs,
        and creates the task if validation passes.

        Displays success message with task ID or error message if validation fails.
        """
        # Get title from user
        title_input = input("Enter task title: ").strip()

        # Validate title
        title_valid, title_error = self.validation_agent.validate_title(title_input)
        if not title_valid:
            self.display_error(title_error)
            return

        # Get description from user
        description_input = input("Enter task description: ").strip()

        # Validate description
        desc_valid, desc_error = self.validation_agent.validate_description(description_input)
        if not desc_valid:
            self.display_error(desc_error)
            return

        # Both inputs valid - create task
        new_task = self.task_manager.add_task(title_input, description_input)

        # Display success message
        print(f"\n[OK] Task created successfully! (ID: {new_task.id})")
        print(f"  Title: {new_task.title}")
        print(f"  Description: {new_task.description}\n")

    def handle_complete(self):
        """Handle the 'complete' command to toggle task completion status.

        Prompts user for task ID, validates it exists, and toggles
        the completion status.

        Displays success message with new status or error if validation fails.
        """
        # Get task ID from user
        task_id_input = input("Enter task ID to toggle completion: ").strip()

        # Convert to integer
        try:
            task_id = int(task_id_input)
        except ValueError:
            self.display_error("Task ID must be a number")
            return

        # Get list of existing task IDs for validation
        existing_ids = [task.id for task in self.task_manager.get_all_tasks()]

        # Validate task ID exists
        id_valid, id_error = self.validation_agent.validate_task_id(task_id, existing_ids)
        if not id_valid:
            self.display_error(id_error)
            return

        # Toggle the task completion status
        try:
            updated_task = self.task_manager.toggle_complete(task_id)

            # Display success message with new status
            status_word = "completed" if updated_task.completed else "incomplete"
            status_icon = "[✓]" if updated_task.completed else "[ ]"

            print(f"\n✓ Task {updated_task.id} marked as {status_word} {status_icon}")
            print(f"  Title: {updated_task.title}\n")
        except ValueError as e:
            # This shouldn't happen if validation passed, but handle it anyway
            self.display_error(str(e))

    def handle_update(self):
        """Handle the 'update' command to modify task title and/or description.

        Prompts user for task ID and new values, validates inputs,
        and updates the task if validation passes.

        Displays success message or error if validation fails.
        """
        # Get task ID from user
        task_id_input = input("Enter task ID to update: ").strip()

        # Convert to integer
        try:
            task_id = int(task_id_input)
        except ValueError:
            self.display_error("Task ID must be a number")
            return

        # Get list of existing task IDs for validation
        existing_ids = [task.id for task in self.task_manager.get_all_tasks()]

        # Validate task ID exists
        id_valid, id_error = self.validation_agent.validate_task_id(task_id, existing_ids)
        if not id_valid:
            self.display_error(id_error)
            return

        # Get new title (optional)
        print("Enter new title (press Enter to keep current):")
        new_title_input = input().strip()

        # Get new description (optional)
        print("Enter new description (press Enter to keep current):")
        new_description_input = input().strip()

        # Check if user provided at least one update
        if not new_title_input and not new_description_input:
            self.display_error("No updates provided. Please enter a new title or description.")
            return

        # Validate new title if provided
        new_title = None
        if new_title_input:
            title_valid, title_error = self.validation_agent.validate_title(new_title_input)
            if not title_valid:
                self.display_error(title_error)
                return
            new_title = new_title_input

        # Validate new description if provided
        new_description = None
        if new_description_input:
            desc_valid, desc_error = self.validation_agent.validate_description(new_description_input)
            if not desc_valid:
                self.display_error(desc_error)
                return
            new_description = new_description_input

        # Update the task
        try:
            updated_task = self.task_manager.update_task(task_id, title=new_title, description=new_description)

            # Display success message
            print(f"\n✓ Task {updated_task.id} updated successfully!")
            print(f"  Title: {updated_task.title}")
            print(f"  Description: {updated_task.description}\n")
        except ValueError as e:
            # This shouldn't happen if validation passed, but handle it anyway
            self.display_error(str(e))

    def handle_delete(self):
        """Handle the 'delete' command to remove a task.

        Prompts user for task ID, validates it exists, and deletes the task.

        Displays success message with deleted task details or error if validation fails.
        """
        # Get task ID from user
        task_id_input = input("Enter task ID to delete: ").strip()

        # Convert to integer
        try:
            task_id = int(task_id_input)
        except ValueError:
            self.display_error("Task ID must be a number")
            return

        # Get list of existing task IDs for validation
        existing_ids = [task.id for task in self.task_manager.get_all_tasks()]

        # Validate task ID exists
        id_valid, id_error = self.validation_agent.validate_task_id(task_id, existing_ids)
        if not id_valid:
            self.display_error(id_error)
            return

        # Delete the task
        try:
            deleted_task = self.task_manager.delete_task(task_id)

            # Display success message
            print(f"\n✓ Task {deleted_task.id} deleted successfully!")
            print(f"  Title: {deleted_task.title}")
            print(f"  Description: {deleted_task.description}\n")
        except ValueError as e:
            # This shouldn't happen if validation passed, but handle it anyway
            self.display_error(str(e))

    def handle_help(self):
        """Display available commands and their descriptions."""
        print("\n" + "=" * 70)
        print("  AVAILABLE COMMANDS".center(70))
        print("=" * 70)
        print("\n  view       - Display all tasks with their status")
        print("  add        - Create a new task")
        print("  complete   - Toggle task completion status")
        print("  update     - Modify task title and/or description")
        print("  delete     - Remove a task")
        print("  help       - Show this help message")
        print("  exit       - Exit the application\n")
        print("=" * 70 + "\n")

    def handle_exit(self):
        """Handle exit command by returning False to stop REPL loop."""
        print("\nThank you for using Todo Application. Goodbye!\n")
        return False  # Signal to stop the REPL loop

    def parse_command(self, user_input: str) -> str:
        """Parse user input to extract command.

        Args:
            user_input: Raw input from user

        Returns:
            Lowercase command string, or empty string if invalid
        """
        if not user_input:
            return ""

        # Extract first word as command, convert to lowercase
        command = user_input.strip().lower().split()[0] if user_input.strip() else ""
        return command

    def run(self):
        """Main REPL loop for the CLI application.

        Displays welcome message, then continuously prompts for commands
        until exit command is received or KeyboardInterrupt (Ctrl+C).
        """
        # Display welcome message
        self.display_welcome()

        # REPL loop
        running = True
        while running:
            try:
                # Get user input
                user_input = input("Enter command (or 'help' for options): ").strip()

                # Parse command
                command = self.parse_command(user_input)

                # Route to appropriate handler
                if command in self.commands:
                    result = self.commands[command]()

                    # Handle exit command (returns False)
                    if command == 'exit' and result is False:
                        running = False
                elif command:
                    # Unknown command
                    self.display_error(f"Unknown command: '{command}'. Type 'help' for available commands.")
                # Empty command - just continue loop

            except KeyboardInterrupt:
                # Handle Ctrl+C gracefully
                print("\n\nInterrupted. Type 'exit' to quit or 'help' for commands.\n")
                continue
            except Exception as e:
                # Catch any unexpected errors
                self.display_error(f"An unexpected error occurred: {str(e)}")
                continue
