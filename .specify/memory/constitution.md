<!--
Sync Impact Report:
- Version change: 1.0.0 → 2.0.0
- Modified principles: Completely new constitution based on user input
- Added sections: All sections based on user's Todo application constitution
- Removed sections: Template placeholder sections
- Templates requiring updates:
  - .specify/templates/plan-template.md ⚠ pending
  - .specify/templates/spec-template.md ⚠ pending
  - .specify/templates/tasks-template.md ⚠ pending
  - .specify/templates/commands/*.md ⚠ pending
- Follow-up TODOs: None
-->

# Todo Application Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development must follow Spec-Driven Development methodology. No code should be written without first having a clear specification. Claude Code MUST read all specs before writing code and refuse to implement features without specs.

### II. No Manual Code by Humans
Code is generated only by Claude Code. Humans write and refine specifications only. This ensures consistency and traceability from specification to implementation.

### III. Python-First Implementation
All code must be written in Python 3.13+ with a console-based interface. The application uses in-memory data storage only, with no external dependencies or persistence to disk.

### IV. Feature Completeness
Only implement features defined in specifications. Claude Code MUST NOT add features not defined in specs, use external libraries, persist data to disk, or skip error handling defined in specs.

### V. CLI Interface Only
The application has a command-line interface only. Input/output follows standard CLI patterns with in-memory data structures (list, dict) for data management.

## Technical Constraints

- Python 3.13+ required
- CLI interface only
- In-memory data structures (list, dict)
- Single process execution
- No networking, no database, no files
- Console-based Todo application only

## Development Workflow

1. Constitution (this file) - supreme governance document
2. Project overview spec
3. Feature specs
4. Implementation by Claude Code
5. If something is wrong → update spec, not code

Claude Code MUST:
- Read all specs before writing code
- Refuse to implement features without specs
- Generate clean, readable Python code
- Follow acceptance criteria exactly
- Keep logic simple and traceable to specs

## Governance

This document is the supreme constitution of this project. All agents, including Claude Code, MUST obey it. If any instruction conflicts with this file, this file wins. All behavior must trace back to a spec. Specs must be readable by judges and spec history must be preserved.

**Version**: 2.0.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-04