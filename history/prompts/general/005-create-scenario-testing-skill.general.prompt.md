---
id: 005
title: Create scenario-testing skill
stage: general
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /skills
labels: ["skills", "spec-verification", "setup", "testing"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .claude/skills/scenario-testing.md
tests:
  - none
---

## Prompt

/skills
Name: scenario-testing
Used by: verification
Capability:
- Simulate user scenarios
- Detect failure cases

## Response snapshot

Created the scenario-testing skill file at `.claude/skills/scenario-testing.md`. The skill is designed for the spec-verification agent and documents its capabilities for simulating user scenarios and detecting failure cases. Added comprehensive description covering verification timing, key outputs including scenario simulation results and failure detection, and detailed testing approach organized into three sections: Scenario Simulation (happy paths, edge cases, error handling), Failure Detection (identifying gaps and unhandled conditions), and Verification Criteria (checklist for complete implementation validation).

## Outcome

- ✅ Impact: Defined verification skill for the spec-verification agent
- 🧪 Tests: No tests required for skill definition
- 📁 Files: Created `.claude/skills/scenario-testing.md`
- 🔁 Next prompts: Create additional skills for remaining agents
- 🧠 Reflection: Skill successfully documented with comprehensive testing and verification approach

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A (documentation task)
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): N/A
