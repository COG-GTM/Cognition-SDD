# Spec-Driven Development (SDD) Process

## Overview

Spec-Driven Development is a structured methodology where specifications are the single source of truth that drive all implementation. Every feature begins with a spec, progresses through requirements and design, and only then moves to code — with tests written before implementation.

## The SDD Pipeline

```
Spec Init → Requirements → Design → Tasks → Tests (TDD) → Implementation → Verification
```

### Phase 1: Spec Initialization

- Create a new spec directory under `specs/[feature-name]/`
- Define the high-level objective and scope
- Identify stakeholders and constraints
- Use the spec templates in `specs/_templates/`

### Phase 2: Requirements

- Write requirements in EARS (Easy Approach to Requirements Syntax) format
- Each requirement must be:
  - **Testable** — can be verified through automated tests
  - **Unambiguous** — one interpretation only
  - **Complete** — includes acceptance criteria
  - **Traceable** — links back to a user need or system constraint
- Requirements are reviewed and approved before proceeding to design

### Phase 3: Design

- Define the technical architecture to satisfy requirements
- Include:
  - Component diagram (which modules/services are involved)
  - Data models (schemas, types, interfaces)
  - API contracts (endpoints, request/response shapes)
  - Sequence diagrams for complex flows
- Design must trace back to specific requirements
- Design is reviewed and approved before proceeding to tasks

### Phase 4: Task Decomposition

- Break the design into discrete, implementable tasks
- Each task should be:
  - **Small** — completable in 1-4 hours
  - **Independent** — minimal dependencies on other tasks
  - **Testable** — has clear pass/fail criteria
- Define task dependencies and execution order
- Each task references the design section it implements

### Phase 5: Test-First Implementation (TDD)

For each task:
1. Write failing tests based on the task's acceptance criteria
2. Implement the minimum code to make tests pass
3. Refactor while keeping tests green
4. Update the implementation log
5. Move to the next task

### Phase 6: Verification

- All tests pass (unit, integration, e2e)
- Code coverage meets thresholds
- Implementation matches the design document
- Requirements are traceable to tests
- Documentation is updated

## Windsurf Integration

### Using Cascade for SDD

- **Spec creation**: Ask Cascade to generate specs using the templates in `specs/_templates/`
- **Requirements review**: Cascade can validate requirements against EARS format
- **Design generation**: Cascade produces designs with proper traceability to requirements
- **Task breakdown**: Cascade decomposes designs into ordered, dependency-tracked tasks
- **TDD execution**: Cascade follows the red-green-refactor cycle for each task

### Rules Enforce the Process

The rules in this directory ensure Cascade:
- Always writes tests before implementation
- Follows naming conventions consistently
- Validates input at boundaries
- Never commits secrets
- Maintains traceability between specs, tests, and code

### Memories Preserve Context

Memories capture:
- Architecture decisions and their rationale
- Team conventions that evolve over time
- Project-specific patterns and anti-patterns
- Context from previous sessions that inform future work

### Workflows Automate the Pipeline

Workflows in `.windsurf/workflows/` provide repeatable automation for:
- Creating new specs from templates
- Running the full TDD cycle
- Modernizing legacy code
- Reviewing and merging pull requests

## Anti-Patterns to Avoid

- **Code first, spec later**: Never write code before the spec is approved
- **Vibe coding**: Never generate code without structure, tests, or traceability
- **Spec drift**: If the implementation needs to deviate from the spec, update the spec first
- **Test-after**: Writing tests after code misses edge cases and encodes bugs as "expected behavior"
- **Monolithic specs**: Keep specs focused — one feature per spec directory
