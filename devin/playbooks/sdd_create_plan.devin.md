# SDD Phase 2: Create Implementation Plan

## Overview
Create a technical implementation plan that defines HOW to build the feature described in an approved specification.

## What's Needed From User
- Path to approved spec.md file (e.g., `specs/003-chat-system/spec.md`)
- Technology preferences or constraints (if any)

## Procedure
1. Read `memory/constitution.md` to understand our architectural principles
2. Read the approved `specs/<feature-id>/spec.md` file thoroughly
3. Verify the spec has no remaining `[NEEDS CLARIFICATION]` markers - if it does, stop and notify the user
4. Copy `specs/template/plan.md` to `specs/<feature-id>/plan.md`
5. Fill in the implementation plan template with:
   - Technology stack choices with rationale
   - Architecture and component design
   - Data models and schemas
   - API contracts and interfaces
   - Testing strategy
   - Implementation phases
6. Check each constitutional gate (Simplicity, Anti-Abstraction, Integration-First)
7. If any gate fails, document the justification in "Complexity Tracking" section
8. Create supporting documents as needed:
   - `data-model.md`: Entity definitions and relationships
   - `contracts/`: API specifications, schemas, event definitions
   - `quickstart.md`: Key validation scenarios
9. Commit only files in `specs/<feature-id>/` directory and create a PR
10. In the PR description, include:
    - Link to the spec that this plan implements
    - Summary of key technical decisions
    - Any constitutional gate violations and their justifications

## Specifications
- The plan.md must exist in `specs/<feature-id>/`
- All technical decisions must trace back to specific requirements in spec.md
- Constitutional gates must be checked and documented
- PR must only touch files in `specs/` directory - no code changes

## Advice and Pointers
- Map each technical decision back to specific requirements in the spec
- Prefer simple, proven technologies over novel ones
- Follow the constitution strictly - document any violations
- Think about testability: how will we verify each requirement?
- Consider the test-first order: contracts → tests → implementation

## Forbidden Actions
- Do NOT edit any source code files
- Do NOT edit test files (tests come in the implementation phase)
- Do NOT edit infrastructure or configuration files
- Do NOT proceed if spec.md has `[NEEDS CLARIFICATION]` markers
- Do NOT add speculative features not in the spec
