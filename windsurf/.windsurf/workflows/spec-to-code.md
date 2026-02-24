# Spec-to-Code Workflow

This workflow guides Cascade through the full Spec-Driven Development pipeline: from feature idea to tested, working code.

## Trigger

Invoke this workflow when starting a new feature. Usage: `/spec-to-code [feature description]`

## Steps

### Step 1: Initialize Spec

- Create a new directory under `specs/[feature-name]/`
- Copy templates from `specs/_templates/` into the new directory
- Fill in the spec header with: feature name, date, author, and objective

### Step 2: Define Requirements

- Open `specs/[feature-name]/requirements.md`
- Write requirements using EARS format:
  - **Ubiquitous**: "The [system] shall [action]"
  - **Event-driven**: "When [event], the [system] shall [action]"
  - **State-driven**: "While [state], the [system] shall [action]"
  - **Conditional**: "If [condition], then the [system] shall [action]"
- Each requirement must have:
  - Unique ID (REQ-001, REQ-002, etc.)
  - Description in EARS format
  - Acceptance criteria
  - Priority (Must/Should/Could)
- Present requirements to user for review before proceeding

### Step 3: Create Design

- Open `specs/[feature-name]/design.md`
- Define technical design that satisfies all requirements
- Include:
  - Architecture overview
  - Data models with field types
  - API contracts (method, path, request body, response)
  - Component interactions
- Each design element must reference the requirement(s) it addresses
- Present design to user for review before proceeding

### Step 4: Decompose into Tasks

- Open `specs/[feature-name]/tasks.md`
- Break the design into ordered, implementable tasks
- Each task includes:
  - Task ID (TASK-001, etc.)
  - Description
  - Design reference (which design element it implements)
  - Dependencies (which tasks must complete first)
  - Acceptance criteria (what tests will verify)
  - Estimated complexity (S/M/L)
- Present task list to user for review before proceeding

### Step 5: Implement with TDD

For each task in dependency order:

1. **Write failing tests** based on the task's acceptance criteria
2. **Run tests** — confirm they fail (Red phase)
3. **Write implementation** — minimum code to make tests pass
4. **Run tests** — confirm they pass (Green phase)
5. **Refactor** — clean up code while keeping tests green
6. **Log progress** — update `specs/[feature-name]/implementation-log.md`

### Step 6: Verify

- Run full test suite — all tests must pass
- Check coverage meets thresholds (80%+ line coverage)
- Verify each requirement has at least one test covering it
- Update documentation if needed
- Create a summary of what was built and how it maps to the spec

## Output

At completion, the following artifacts exist:
- `specs/[feature-name]/requirements.md` — Approved requirements
- `specs/[feature-name]/design.md` — Approved design
- `specs/[feature-name]/tasks.md` — Task breakdown with status
- `specs/[feature-name]/implementation-log.md` — Implementation record
- Source code in `src/` with full test coverage in `tests/`
