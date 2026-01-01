# Todo App Constitution

## Core Principles

### I. Spec-Driven Development (SDD)
Every feature must have a corresponding specification in `specs/`. No code is written until the spec, plan, and tasks are approved.

### II. Simple & Clean Code
Maintain high code quality focusing on readability and simplicity. Avoid over-engineering in early phases.

### III. In-Memory State (Phase I)
State is maintained in memory for Phase I. Use appropriate data structures for efficiency.

### IV. Test-First
Tests should be considered part of the implementation. Every feature should be testable.

### V. Type Safety
Use Python type hints for all function signatures and variable declarations to ensure robustness.

## Technical Constraints
- **Runtime**: Python 3.13+
- **Package Manager**: UV
- **Target OS**: Linux (WSL2 for Windows)

## Governance
This constitution is the source of truth for all development practices. Changes require updates to this file first.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
