# Pull Request Review Workflow

This workflow guides Cascade through a structured code review process that enforces team standards and catches issues before merge.

## Trigger

Invoke this workflow when reviewing a pull request. Usage: `/pr-review`

## Steps

### Step 1: Spec Traceability Check

- Identify which spec this PR implements
- Verify all tasks marked as "done" in the spec are actually implemented
- Check that no code was added that isn't covered by a spec task
- Flag any unspecified changes for discussion

### Step 2: Test Coverage Review

- Verify tests exist for all new/changed functionality
- Check that tests follow TDD patterns:
  - Tests are meaningful (not just asserting `true`)
  - Tests cover happy path, error cases, and edge cases
  - Test names describe the behavior being tested
- Run the test suite — all tests must pass
- Check coverage report — coverage must not decrease

### Step 3: Code Quality Review

Check against team standards:

- [ ] **Naming**: Follows conventions (kebab-case files, PascalCase classes, etc.)
- [ ] **Structure**: Functions are focused and under 30 lines
- [ ] **Types**: Strict typing used everywhere, no `any` types
- [ ] **Documentation**: Public functions have docstrings/JSDoc
- [ ] **Error Handling**: Errors handled explicitly, not silently swallowed
- [ ] **Imports**: Organized and grouped correctly

### Step 4: Security Review

Check against security standards:

- [ ] No secrets or credentials in the code
- [ ] Input validation on all external boundaries
- [ ] Parameterized queries for database operations
- [ ] No sensitive data in log statements
- [ ] Proper authentication/authorization on endpoints
- [ ] Dependencies scanned for vulnerabilities

### Step 5: Architecture Review

- Does the code follow existing patterns in the codebase?
- Are new dependencies justified and minimal?
- Is the code in the right location (correct module/package)?
- Are there any circular dependencies introduced?
- Is the separation of concerns maintained?

### Step 6: Generate Review Summary

Produce a structured review with:

```markdown
## PR Review Summary

### Spec Traceability
- Spec: [link to spec]
- Tasks covered: [list]
- Missing implementations: [list or "None"]

### Test Assessment
- New tests added: [count]
- Coverage change: [+/-X%]
- Missing test cases: [list or "None"]

### Issues Found
#### Blocking (must fix before merge)
- [issue description and location]

#### Non-blocking (should fix, can be follow-up)
- [issue description and location]

#### Suggestions (optional improvements)
- [suggestion and rationale]

### Recommendation
[APPROVE / REQUEST CHANGES / NEEDS DISCUSSION]
```
