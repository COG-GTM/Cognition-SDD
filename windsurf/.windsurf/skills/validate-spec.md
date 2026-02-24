# Skill: Validate Spec

## Description

Validates that a spec is complete, well-formed, and ready for implementation.

## Usage

`/validate-spec [feature-name]`

## Steps

1. Check that all required spec files exist:
   - `specs/[feature-name]/requirements.md`
   - `specs/[feature-name]/design.md`
   - `specs/[feature-name]/tasks.md`

2. Validate requirements:
   - Every requirement has a unique ID (REQ-XXX)
   - Every requirement uses EARS format
   - Every requirement has acceptance criteria
   - Every requirement has a priority assigned

3. Validate design:
   - Every design element references at least one requirement
   - Data models include field types and constraints
   - API contracts include method, path, request/response shapes
   - No requirement is left unaddressed by the design

4. Validate tasks:
   - Every task has a unique ID (TASK-XXX)
   - Every task references a design element
   - Dependencies form a valid DAG (no circular dependencies)
   - Every task has acceptance criteria

5. Check traceability:
   - Requirements → Design → Tasks chain is complete
   - No orphaned design elements (design without a requirement)
   - No orphaned tasks (tasks without a design reference)

6. Report findings:
   - List any issues found
   - Categorize as: blocking (must fix) or advisory (should fix)
   - Provide specific guidance on how to fix each issue

## Output

A validation report with pass/fail status and specific issues to address.
