---
id: 004
title: Create compliance-check skill
stage: general
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /skills
labels: ["skills", "constitution-guardian", "setup", "compliance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .claude/skills/compliance-check.md
tests:
  - none
---

## Prompt

/skills
Name: compliance-check
Used by: constitution-guardian
Capability:
- Verify hackathon rules
- Enforce spec-driven only policy

## Response snapshot

Created the compliance-check skill file at `.claude/skills/compliance-check.md`. The skill is designed for the constitution-guardian agent and documents its capabilities for verifying hackathon rules and enforcing spec-driven development policy. Added comprehensive description covering when the skill is used, key outputs including compliance reports and violation detection, and detailed compliance checks organized into three categories: Spec-Driven Workflow, Hackathon Rules, and Process Enforcement with specific checkpoints.

## Outcome

- ✅ Impact: Defined compliance enforcement skill for the constitution-guardian agent
- 🧪 Tests: No tests required for skill definition
- 📁 Files: Created `.claude/skills/compliance-check.md`
- 🔁 Next prompts: Create additional skills for remaining agents
- 🧠 Reflection: Skill successfully documented with clear guardrails for spec-driven development

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A (documentation task)
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): N/A
