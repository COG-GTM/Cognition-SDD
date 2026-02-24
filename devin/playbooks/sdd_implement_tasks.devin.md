# SDD Phase 4: Implement Tasks

## Overview
Implement a subset of tasks from an approved task list, following test-first development.

## What's Needed From User
- Path to approved tasks.md file (e.g., `specs/003-chat-system/tasks.md`)
- Which tasks to implement in this session (e.g., "tasks 1-4")

## Procedure
1. Read `memory/constitution.md` to refresh on architectural principles
2. Read `specs/<feature-id>/spec.md` to understand requirements
3. Read `specs/<feature-id>/plan.md` to understand technical approach
4. Read `specs/<feature-id>/tasks.md` and identify the tasks for this session
5. List the specific tasks you'll tackle (e.g., "Implementing tasks 1, 2, 3")
6. For each task, follow test-first order:
   - Create or update contracts/API specifications first
   - Create or update test files
   - Run tests to verify they FAIL (Red phase)
   - Implement source code to make tests pass (Green phase)
   - Refactor if needed while keeping tests green
7. After completing each task, update `tasks.md` with status:
   - Mark completed tasks with `[DONE]`
   - Add notes about any deviations or discoveries
8. Run linting and type checking
9. Commit changes and create a PR
10. In the PR description, include:
    - Link to spec, plan, and tasks
    - List of completed tasks
    - Summary of what was implemented
    - Any issues or blockers encountered

## Specifications
- All tests must be written before implementation code
- Tests must fail before implementation (Red phase)
- Implementation must make tests pass (Green phase)
- tasks.md must be updated with completion status
- Code must pass linting and type checking

## Advice and Pointers
- Work on 3-7 tasks per session for manageable PRs
- Always verify tests fail before implementing
- Follow the constitution strictly
- Update tasks.md as you go, not at the end
- If you discover the plan is wrong, stop and discuss with the user

## Forbidden Actions
- Do NOT write implementation code before tests
- Do NOT skip the Red phase (tests must fail first)
- Do NOT implement tasks that aren't in tasks.md
- Do NOT violate constitutional principles
- Do NOT mark tasks as done if tests are failing
