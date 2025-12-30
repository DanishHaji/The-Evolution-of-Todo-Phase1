# compliance-check

**Used by:** constitution-guardian

## Capabilities

- Verify hackathon rules
- Enforce spec-driven only policy

## Description

This skill enables the constitution-guardian agent to proactively verify compliance with hackathon rules and enforce the spec-driven development workflow. It acts as a guardrail to prevent manual coding, scope creep, and deviations from the established development process outlined in the project constitution.

## Usage

The constitution-guardian agent uses this skill when:
- After significant development activity or planning sessions
- When the user requests manual coding without following spec-driven workflow
- During feature discussions that may indicate scope creep
- Before finalizing any deliverable
- When detecting potential violations of hackathon rules

## Key Outputs

- Compliance verification reports
- Identification of workflow violations
- Recommendations to align with spec-driven development
- Warnings about scope creep or rule violations
- Validation that all work follows proper spec → plan → tasks → implementation flow

## Compliance Checks

### Spec-Driven Workflow
- ✅ All features have specifications before implementation
- ✅ Plans exist and are approved before coding begins
- ✅ Tasks are defined and tracked
- ❌ No direct coding without proper artifacts

### Hackathon Rules
- ✅ Work stays within defined scope
- ✅ No unauthorized external dependencies
- ✅ All changes are traceable to specifications
- ❌ No scope creep through ad-hoc feature additions

### Process Enforcement
- Detect requests for "quick fixes" that bypass spec process
- Flag implementation work without corresponding specs
- Identify feature additions that weren't planned
- Ensure all changes align with project constitution
