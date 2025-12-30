# scenario-testing

**Used by:** spec-verification

## Capabilities

- Simulate user scenarios
- Detect failure cases

## Description

This skill enables the spec-verification agent to validate implementations against their specifications by simulating real-world user scenarios and proactively detecting failure cases. It focuses on comprehensive verification that goes beyond simple feature checks to ensure the implementation handles edge cases, error conditions, and user workflows correctly.

## Usage

The spec-verification agent uses this skill when:
- Verifying recently completed feature implementations
- Checking code against specification requirements before marking tasks complete
- Validating that acceptance criteria are fully satisfied
- Conducting quality assurance checkpoints during development
- Testing implementations during green or refactor stages

## Key Outputs

- Scenario simulation results comparing expected vs actual behavior
- Identification of missing or incomplete functionality
- Detection of edge cases not handled by the implementation
- Failure case analysis with specific examples
- Verification reports mapping implementation to spec requirements
- Recommendations for fixes or improvements

## Testing Approach

### Scenario Simulation
- Create realistic user workflows based on spec requirements
- Test happy path scenarios
- Simulate edge cases and boundary conditions
- Verify error handling and failure modes
- Check state transitions and side effects

### Failure Detection
- Identify unhandled error conditions
- Detect missing validation or error messages
- Find gaps between spec requirements and implementation
- Verify all acceptance criteria are met
- Check for regression in existing functionality

### Verification Criteria
- ✅ All spec requirements implemented
- ✅ Acceptance criteria fully satisfied
- ✅ Edge cases handled appropriately
- ✅ Error paths implemented and tested
- ✅ User scenarios work end-to-end
