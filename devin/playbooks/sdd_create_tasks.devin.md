# SDD Phase 3: Generate Task List

## Overview
Generate an actionable task list from an approved implementation plan.

## What's Needed From User
- Path to approved plan.md file (e.g., `specs/003-chat-system/plan.md`)

## Procedure
1. Read `specs/<feature-id>/plan.md` thoroughly
2. Read any supporting documents:
   - `specs/<feature-id>/data-model.md`
   - `specs/<feature-id>/contracts/`
   - `specs/<feature-id>/quickstart.md`
3. Create `specs/<feature-id>/tasks.md` with:
   - Numbered task list derived from the plan
   - Mark parallelizable tasks with `[P]`
   - Group tasks into phases (contracts, tests, implementation)
   - Specify file creation order (contracts → tests → source)
4. Ensure tasks follow test-first order:
   - Phase 1: Create contracts and API specifications
   - Phase 2: Create test files (contract → integration → e2e → unit)
   - Phase 3: Create source files to make tests pass
5. Mark dependencies between tasks
6. Commit tasks.md and create a PR (or add to existing plan PR)
7. In the PR description, include:
   - Link to the plan this implements
   - Number of tasks and estimated phases
   - Which tasks can be parallelized

## Specifications
- The tasks.md file must exist in `specs/<feature-id>/`
- Tasks must be specific and actionable
- Test-first order must be enforced
- Parallelizable tasks must be marked with `[P]`

## Advice and Pointers
- Break down the plan into concrete, verifiable tasks
- Each task should be completable in one focused work session
- Group related tasks together
- Ensure contracts and tests are created before implementation
- Mark tasks that have no dependencies as `[P]` for parallel execution

## Forbidden Actions
- Do NOT edit any source code files
- Do NOT edit test files
- Do NOT create tasks that violate the constitution
- Do NOT skip the test-first ordering
