# readability-formatting

**Used by:** cli-ux-enhancer

## Capabilities

- Produce clean CLI output
- Show status icons like [✓] or [ ]
- Provide clear prompts

## Description

This skill enables the cli-ux-enhancer agent to improve the user experience and readability of CLI outputs by applying consistent formatting, meaningful status indicators, and clear user prompts. It focuses on making command-line interfaces intuitive and visually scannable while maintaining professional aesthetics.

## Usage

The cli-ux-enhancer agent uses this skill when:
- Reviewing newly implemented CLI commands
- Improving existing CLI output that is cluttered or unclear
- Adding status indicators to command outputs
- Designing user prompts and interactive elements
- Formatting lists, tables, and structured data in the terminal
- Enhancing error messages and user feedback

## Key Outputs

- Clean, well-structured CLI output with consistent spacing
- Status indicators using symbols (✓, ✗, !, •, ▸, etc.)
- Clear and concise user prompts
- Properly formatted lists, tables, and hierarchical data
- Color-coded output recommendations (when appropriate)
- Improved error messages with actionable guidance

## Formatting Guidelines

### Status Indicators
- `[✓]` or `[✔]` - Success, completed task
- `[✗]` or `[×]` - Error, failed operation
- `[ ]` - Pending, not started
- `[!]` - Warning, attention needed
- `[▸]` or `[→]` - In progress, current step
- `[•]` - Bullet point, list item
- `[i]` - Information, notice

### Output Structure
- Use consistent indentation (2 or 4 spaces)
- Add blank lines between logical sections
- Align columns in tabular data
- Keep line width reasonable (80-120 characters)
- Group related information together

### User Prompts
- Be concise and specific
- Show available options clearly
- Indicate required vs optional inputs
- Provide examples when helpful
- Use consistent prompt format throughout

### Readability Principles
- **Scannable**: Users should quickly grasp status and results
- **Consistent**: Use same patterns for similar information
- **Informative**: Provide context without overwhelming
- **Actionable**: Include next steps or available commands
