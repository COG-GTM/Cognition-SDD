# Implementation PR Template

Use this template for PRs that implement features following SDD methodology.

---

## Feature Specification

**Required:** Link to the specification and planning documents

- Spec: `specs/XXX-feature-name/spec.md`
- Plan: `specs/XXX-feature-name/plan.md`
- Tasks: `specs/XXX-feature-name/tasks.md`

## Tasks Implemented

List the specific tasks from tasks.md that this PR implements:

- [x] Task 1: Description of task 1
- [x] Task 2: Description of task 2
- [x] Task 3: Description of task 3
- [ ] Task 4: (not in this PR, will be in next PR)

## Summary

Brief description of what this PR accomplishes and how it implements the spec.

## Testing

Verification that all quality gates pass:

- [ ] All tests pass (including new tests written for this feature)
- [ ] Linting passes
- [ ] Type checking passes
- [ ] Tests were written BEFORE implementation (Red-Green-Refactor)

## Constitutional Compliance

Verification that this implementation follows our architectural principles:

- [ ] Follows test-first approach (tests written before implementation)
- [ ] Aligns with approved plan (no deviations without documentation)
- [ ] No constitutional violations (or violations are documented and justified)
- [ ] Simplicity gate: Using ≤3 projects
- [ ] Anti-abstraction gate: Using frameworks directly
- [ ] Integration-first gate: Tests use real dependencies where appropriate

## Changes Made

### Files Added
- List new files created

### Files Modified
- List existing files changed

### Files Deleted
- List files removed (if any)

## Deviations from Plan

If this PR deviates from the approved plan, explain why:

- None / [Explain deviations here]

## Next Steps

What needs to happen after this PR:

- [ ] Remaining tasks from tasks.md (list task numbers)
- [ ] Follow-up work (if any)
- [ ] Documentation updates (if needed)

## Screenshots / Demos

If applicable, include screenshots or demo videos showing the feature working.

---

## Reviewer Checklist

For reviewers to verify:

- [ ] PR links to valid spec/plan/tasks files
- [ ] Implemented tasks match what's described in tasks.md
- [ ] Tests exist and pass
- [ ] Code follows the approved plan
- [ ] Constitutional principles are followed
- [ ] No premature abstractions or over-engineering

---

**Note to reviewers:** This PR should be reviewed against the approved spec and plan. If the implementation doesn't match the plan, either the plan needs updating or the implementation needs changing.
