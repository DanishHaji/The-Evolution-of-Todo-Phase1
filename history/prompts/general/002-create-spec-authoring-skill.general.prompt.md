---
id: 002
title: Create spec-authoring skill
stage: general
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /skills
labels: ["skills", "spec-writer", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .claude/skills/spec-authoring.md
tests:
  - none
---

## Prompt

/skills
Name: spec-authoring
Used by: spec-writer
Capability:
- Write feature specifications
- Define acceptance criteria
- Identify edge cases

## Response snapshot

Created the spec-authoring skill file at `.claude/skills/spec-authoring.md`. The skill is designed for the spec-writer agent and documents its capabilities including writing feature specifications, defining acceptance criteria, and identifying edge cases. Added comprehensive description and usage information to make the skill's purpose and outputs clear.

## Outcome

- ✅ Impact: Defined first skill for the spec-writer agent
- 🧪 Tests: No tests required for skill definition
- 📁 Files: Created `.claude/skills/spec-authoring.md`
- 🔁 Next prompts: Create additional skills for other agents
- 🧠 Reflection: Skill successfully documented with clear capabilities and usage patterns

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A (documentation task)
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): N/A
