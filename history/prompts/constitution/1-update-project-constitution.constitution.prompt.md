---
id: 1
title: Update project constitution
stage: constitution
date: 2026-01-04
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: 001-docusaurus-homepage-sections
user:
command: /sp.constitution
labels: [constitution, governance, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
---

## Prompt

```text
# AGENTS.md — Project Constitution

## Authority
This document is the supreme constitution of this project.
All agents, including Claude Code, MUST obey it.
If any instruction conflicts with this file, this file wins.

---

## Project Scope
- Phase I only
- Console-based Todo application
- Python language
- In-memory data storage only

---

## Development Philosophy
- Spec-Driven Development is mandatory
- No manual code written by humans
- Code is generated only by Claude Code
- Humans write and refine specifications only

---

## Agent Responsibilities
Claude Code MUST:
- Read all specs before writing code
- Refuse to implement features without specs
- Generate clean, readable Python code
- Follow acceptance criteria exactly
- Keep logic simple and traceable to specs

Claude Code MUST NOT:
- Add features not defined in specs
- Use external libraries
- Persist data to disk
- Skip error handling defined in specs

---

## Technical Constraints
- Python 3.13+
- CLI interface only
- In-memory data structures (list, dict)
- Single process execution
- No networking, no database, no files

---

## Workflow Law
1. Constitution (this file)
2. Project overview spec
3. Feature specs
4. Implementation by Claude
5. If something is wrong → update spec, not code

---

## Evaluation Readiness
- Specs must be readable by judges
- Spec history must be preserved
- All behavior must trace back to a spec
```

## Response snapshot

Constitution updated with the following changes:

- New constitution created for Todo Application
- Core principles defined: Spec-Driven Development, No Manual Code by Humans, Python-First Implementation, Feature Completeness, CLI Interface Only
- Technical constraints aligned with user requirements
- Development workflow established following constitutional governance
- Version updated to 2.0.0 reflecting major change in project governance

## Outcome

- ✅ Impact: Major update to project governance with new constitution for Todo application
- 🧪 Tests: No tests affected
- 📁 Files: Updated .specify/memory/constitution.md with new constitution content
- 🔁 Next prompts: Can proceed with spec creation based on new constitution
- 🧠 Reflection: Constitution now properly reflects the Todo application project requirements

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): Create project specification based on new constitution