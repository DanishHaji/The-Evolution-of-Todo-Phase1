# python-cli-architecture

**Used by:** python-architect

## Capabilities

- Design CLI loop
- Handle commands
- Manage in-memory state

## Description

This skill enables the python-architect agent to design robust Python CLI application architectures. It focuses on creating maintainable command-line interfaces with proper command handling patterns, efficient REPL (Read-Eval-Print Loop) design, and clean in-memory state management strategies.

## Usage

The python-architect agent uses this skill when:
- Designing the main CLI loop and interaction flow
- Architecting command parsing and routing systems
- Planning state management for CLI applications
- Establishing patterns for command handlers and their lifecycle
- Designing data models that live in memory during CLI sessions

## Key Outputs

- CLI loop architecture with clear entry/exit points
- Command handler design patterns
- In-memory state management strategies
- Module organization for CLI applications
- Data flow diagrams for command execution
- Error handling patterns for CLI contexts

## Architectural Considerations

- **Command Pattern**: Structure commands as objects or functions with consistent signatures
- **State Isolation**: Keep state changes predictable and testable
- **User Feedback**: Design clear prompts, responses, and error messages
- **Testability**: Ensure CLI components can be tested without actual terminal interaction
