# Skill: Run Tests

## Description

Runs the project test suite with coverage reporting and summarizes results.

## Usage

`/run-tests [optional: specific test file or directory]`

## Steps

1. Determine the test runner from project configuration:
   - Python: `pytest`
   - TypeScript/JavaScript: `npm test` or `npx vitest`
2. Run the test suite with coverage enabled:
   - Python: `pytest --cov=src --cov-report=term-missing tests/`
   - TypeScript: `npx vitest run --coverage`
3. Parse the output and report:
   - Total tests: passed / failed / skipped
   - Coverage percentage by module
   - Any failing test details with file and line number
4. If tests fail, analyze the failure and suggest fixes
5. If coverage is below 80%, identify untested code paths

## Output

A summary of test results and coverage, with actionable recommendations for any issues found.
