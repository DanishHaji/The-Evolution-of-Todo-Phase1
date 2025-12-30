---
id: 003
title: Create python-cli-architecture skill
stage: general
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /skills
labels: ["skills", "python-architect", "setup", "cli-design"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .claude/skills/python-cli-architecture.md
tests:
  - none
---

## Prompt

/skills
Name: python-cli-architecture
Used by: python-architect
Capability:
- Design CLI loop
- Handle commands
- Manage in-memory state

## Response snapshot

Created the python-cli-architecture skill file at `.claude/skills/python-cli-architecture.md`. The skill is designed for the python-architect agent and documents its capabilities for designing CLI loops, handling commands, and managing in-memory state. Added comprehensive description covering CLI design patterns, usage scenarios, key outputs, and architectural considerations including command patterns, state isolation, user feedback, and testability.

## Outcome

- ✅ Impact: Defined architecture skill for the python-architect agent
- 🧪 Tests: No tests required for skill definition
- 📁 Files: Created `.claude/skills/python-cli-architecture.md`
- 🔁 Next prompts: Create additional skills for remaining agents
- 🧠 Reflection: Skill successfully documented with CLI-specific architectural guidance

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A (documentation task)
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): N/A
