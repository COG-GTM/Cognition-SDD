# Testing Standards

## Test-Driven Development (TDD) Workflow

Follow the Red-Green-Refactor cycle for all new features:

1. **Red**: Write a failing test that defines the expected behavior
2. **Green**: Write the minimum code to make the test pass
3. **Refactor**: Clean up the code while keeping all tests green

### TDD Rules

- Never write production code without a failing test first
- Write only enough test to fail (compilation failures count as failures)
- Write only enough production code to make the failing test pass
- Refactor only when all tests are green
- Each test should test one behavior — not one method, one *behavior*

## Test Structure

### Naming Convention

Use descriptive test names that explain the scenario and expected outcome:

```
test_[unit]_[scenario]_[expected_result]
```

Examples:
- `test_create_task_with_valid_data_returns_task_with_id`
- `test_create_task_with_empty_title_raises_validation_error`
- `test_get_task_by_id_when_not_found_returns_none`

### Arrange-Act-Assert (AAA) Pattern

Every test should follow this structure:

```python
def test_example():
    # Arrange — set up test data and dependencies
    task_data = {"title": "Test Task", "priority": "high"}
    service = TaskService(mock_repository)

    # Act — execute the behavior under test
    result = service.create_task(task_data)

    # Assert — verify the expected outcome
    assert result.title == "Test Task"
    assert result.id is not None
```

## Test Categories

### Unit Tests
- Test individual functions/classes in isolation
- Mock all external dependencies
- Should run in milliseconds
- Located in `tests/unit/`
- Run on every commit

### Integration Tests
- Test interactions between components
- Use real databases/services where practical (test containers)
- Located in `tests/integration/`
- Run before merging to main branch

### End-to-End Tests
- Test complete user workflows through the API
- Use realistic test data
- Located in `tests/e2e/`
- Run in CI/CD pipeline before deployment

## Coverage Requirements

- Minimum 80% line coverage for all new code
- 100% coverage for critical business logic (validation, calculations, state transitions)
- Coverage reports generated on every CI run
- Coverage should never decrease on a PR

## Test Data

- Use factories or builders to create test data — never hardcode large data structures
- Each test creates its own data — no shared mutable state between tests
- Clean up test data after each test (use setup/teardown hooks)
- Use realistic but anonymized data — never use real user data in tests

## Mocking Guidelines

- Mock at the boundary — mock external services, databases, file systems
- Don't mock the thing you're testing
- Prefer fakes over mocks when behavior matters more than call verification
- Verify mock interactions only when the interaction IS the behavior being tested

## Continuous Integration

- All tests must pass before a PR can be merged
- Failed tests block deployment
- Flaky tests are treated as bugs — fix immediately or delete
- Test run time budgets:
  - Unit tests: < 30 seconds total
  - Integration tests: < 2 minutes total
  - E2E tests: < 5 minutes total
