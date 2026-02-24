# TDD Cycle Workflow

This workflow guides Cascade through the Test-Driven Development red-green-refactor cycle for implementing a single task or feature.

## Trigger

Invoke this workflow when implementing a specific task. Usage: `/tdd-cycle [task description or task ID]`

## Steps

### Step 1: Understand the Task

- Read the relevant spec and task definition
- Identify:
  - What behavior needs to be implemented
  - What inputs and outputs are expected
  - What edge cases exist
  - What dependencies are needed

### Step 2: Write the Test (Red Phase)

- Create or open the appropriate test file in `tests/`
- Write a test that:
  - Describes the expected behavior in the test name
  - Follows the Arrange-Act-Assert pattern
  - Tests ONE specific behavior
  - Uses descriptive assertions with clear failure messages
- Run the test — it MUST fail
- If the test passes without new code, the test is not testing the right thing — rewrite it

```
Example test structure:

def test_[unit]_[scenario]_[expected_result]():
    # Arrange
    [set up test data and dependencies]

    # Act
    [call the function/method under test]

    # Assert
    [verify the expected outcome]
```

### Step 3: Make It Pass (Green Phase)

- Write the MINIMUM code needed to make the failing test pass
- Do not:
  - Add functionality not required by the test
  - Optimize prematurely
  - Refactor yet
- Run the test — it MUST pass
- Run ALL tests — nothing should be broken

### Step 4: Refactor (Refactor Phase)

- With all tests green, improve the code:
  - Extract duplicated logic
  - Improve naming
  - Simplify complex expressions
  - Ensure consistent style with existing code
- Run ALL tests after each refactoring step — they must stay green
- If any test fails during refactoring, undo the last change

### Step 5: Add Edge Cases

- Think about what could go wrong:
  - Empty/null inputs
  - Boundary values
  - Invalid data types
  - Concurrent access
  - Error conditions
- For each edge case:
  - Write a failing test
  - Make it pass
  - Refactor if needed

### Step 6: Review and Log

- Run the full test suite one final time
- Check test coverage for the new code
- Update the implementation log with:
  - What was implemented
  - Tests written
  - Decisions made
  - Any deviations from the spec (with justification)

## Rules

- **Never skip the Red phase** — if you can't write a failing test, you don't understand the requirement
- **Never write more code than needed** — each line of production code should be demanded by a test
- **Never refactor with failing tests** — green bar before cleanup
- **One behavior per test** — if a test name has "and" in it, split it into two tests
- **Tests are documentation** — anyone reading the tests should understand the system's behavior
