"""Main entry point for the CLI Todo Application.

This module initializes all agents and starts the main REPL loop.
"""

from src.agents.task_manager import TaskManagerAgent
from src.agents.validation import ValidationAgent
from src.agents.cli_interaction import CLIInteractionAgent


def main():
    """Initialize agents and start the application."""
    # Create agent instances
    task_manager = TaskManagerAgent()
    validation_agent = ValidationAgent()
    cli_agent = CLIInteractionAgent(task_manager, validation_agent)

    # Start REPL loop
    try:
        cli_agent.run()
    except KeyboardInterrupt:
        # Handle Ctrl+C at top level (graceful shutdown)
        print("\n\nShutting down gracefully. Goodbye!\n")
    except Exception as e:
        # Handle any unexpected errors at top level
        print(f"\n\nFatal error: {str(e)}")
        print("Application terminated unexpectedly.\n")


if __name__ == "__main__":
    main()
