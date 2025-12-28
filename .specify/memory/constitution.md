<!--
Sync Impact Report:
- Version change: N/A → 1.0.0 (initial version)
- Added sections: Core Principles (7 principles), Engineering Constraints, Quality Rules, Output Rules
- Removed sections: None
- Templates requiring updates: N/A
- Follow-up TODOs: None
-->
# Hackathon II – Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
Spec-Driven Development is mandatory. No code is written without an approved spec. All behavior must be derived strictly from written specifications.

### II. Human Code Abstinence
The human (user) does NOT write code manually. All implementation must be performed by the AI assistant following specifications.

### III. Simplicity and Beginner-Friendliness
The system must be simple, clean, and beginner-friendly. Python code must follow clean architecture and separation of concerns.

### IV. In-Memory Storage Only
No external databases or files — all data is stored in memory only. This ensures simplicity and avoids persistence complexity.

### V. Console/CLI Runtime Only
No web frameworks, no UI libraries, no cloud dependencies. Runtime: Console / CLI only for maximum simplicity and accessibility.

### VI. Deterministic and Testable Operations
Each task must have a unique ID. All operations must be deterministic and testable to ensure reliability and correctness.

### VII. No Unnecessary Abstractions
No unnecessary abstractions. Keep code simple and focused on essential functionality only.

## Engineering Constraints

- Python version: 3.13+
- Runtime: Console / CLI only
- Storage: In-memory Python data structures
- Each task must have a unique ID
- All operations must be deterministic and testable
- No unnecessary abstractions

## Quality Rules

- Clear function names
- Single responsibility per function
- Human-readable console output
- Graceful handling of invalid input
- No placeholder or pseudo-code in final implementation

## Output Rules

- First ask for clarification ONLY if a spec is ambiguous
- Otherwise, proceed strictly from spec to implementation

## Governance

This constitution governs all development activities for the Hackathon II – Evolution of Todo project. All code changes, architectural decisions, and implementation choices must comply with these principles. Amendments to this constitution require explicit approval and documentation of the changes and their rationale.

**Version**: 1.0.0 | **Ratified**: 2025-12-24 | **Last Amended**: 2025-12-24
