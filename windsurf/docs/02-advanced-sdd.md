# Advanced SDD Practices

This guide covers advanced techniques for getting the most out of Spec-Driven Development with Windsurf.

## Customizing Rules for Your Team

The rules in `.windsurf/rules/` are a starting point. Customize them for your team's specific needs:

### Adding Domain-Specific Rules

Create new rule files for your domain. For example, if your team works on APIs that must comply with specific standards:

```markdown
# api-compliance.md

## API Design Standards

- All endpoints must follow RESTful conventions
- All responses must include correlation IDs for tracing
- All endpoints must be versioned (e.g., /api/v1/)
- Rate limiting headers must be included in responses
- All date/time fields must use ISO 8601 format in UTC
```

### Rule Precedence

When rules in different files conflict, Cascade follows this precedence:
1. Most specific rule (file-level rules override general rules)
2. Most recently updated rule
3. Security rules always take priority

### Sharing Rules Across Teams

Rules travel with the repository. To share rules across multiple projects:
1. Create a base set of rules in a shared repository
2. Copy or symlink them into each project's `.windsurf/rules/` directory
3. Add project-specific rules alongside the shared ones

## Advanced TDD Patterns

### Property-Based Testing

For complex business logic, supplement example-based tests with property-based tests:

```python
from hypothesis import given, strategies as st

@given(title=st.text(min_size=1, max_size=200))
def test_task_create_accepts_any_valid_title(title):
    """Any non-empty string under 200 chars should be accepted."""
    if title.strip():  # exclude whitespace-only strings
        task = TaskCreate(title=title, priority=TaskPriority.LOW)
        assert task.title == title.strip()
```

### Contract Testing

When your API is consumed by other services, add contract tests:

```python
def test_create_task_response_contract():
    """Verify the response shape matches the API contract in the design doc."""
    response = client.post("/api/v1/tasks", json=valid_task_data)
    data = response.json()

    # These fields MUST be present per the design spec
    required_fields = {"id", "title", "status", "priority", "created_at", "updated_at"}
    assert required_fields.issubset(data.keys())
```

### Mutation Testing

Use mutation testing to verify your tests actually catch bugs:

```bash
pip install mutmut
mutmut run --paths-to-mutate=src/
```

If mutation testing finds surviving mutants, it means your tests would pass even if the code were broken — add more specific assertions.

## Legacy Modernization Strategy

The `/legacy-modernize` workflow implements a "context-capture then rebuild" approach. Here's how to use it effectively:

### Phase 1: Context Capture

Before touching any code, document everything:

1. **Automated analysis**: Let Cascade scan the codebase and generate an initial context document
2. **Interview stakeholders**: Capture tribal knowledge that only exists in people's heads
3. **Run the existing system**: Document actual behavior, not just intended behavior
4. **Map data flows**: Understand where data enters, transforms, and exits the system

### Phase 2: Gap Analysis

Compare what exists vs. what's needed:

- Features to preserve exactly as-is
- Features to improve during migration
- Features no longer needed
- New capabilities required
- Compliance/security requirements that have changed

### Phase 3: Modern Spec

Write a complete SDD spec for the modern system:

- Requirements derived from legacy behavior + new needs
- Design using modern patterns (cloud-native, containerized, API-first)
- Tasks ordered for incremental delivery
- Data migration strategy as a first-class concern

### Phase 4: Build and Validate

Implement with TDD, using legacy behavior as the test oracle:

```python
def test_modern_calculation_matches_legacy():
    """Verify the modern system produces the same output as legacy."""
    legacy_result = legacy_system.calculate(input_data)
    modern_result = modern_system.calculate(input_data)
    assert modern_result == legacy_result
```

## Workspace Sharing

One of the key benefits of this approach is that the entire team works with the same context.

### How It Works

1. All rules, memories, and workflows are committed to the repository
2. When a team member opens the project in Windsurf, Cascade loads everything automatically
3. Everyone gets the same standards, the same context, the same workflows
4. No more "it works differently on my machine" for AI assistance

### Team Onboarding

New team members get up to speed by:

1. Cloning the repository
2. Opening in Windsurf
3. Reading the memories (which contain architecture decisions and project context)
4. Running the existing tests to verify setup
5. Starting their first spec-driven feature

### Evolving Standards

As the team learns what works:

1. Update rules based on patterns that emerge
2. Add new memories when architecture decisions are made
3. Create new workflows for processes that become repetitive
4. Review and update specs when requirements change

## Metrics and Traceability

### Spec Completion Tracking

Each spec's `tasks.md` includes a completion checklist. Use this to track:
- How many tasks are complete vs. total
- Test count and pass rate
- Coverage percentage
- Deviations from the original spec

### Requirement Traceability

The traceability matrix in each design document maps:
- Requirements → Design components → API endpoints → Tests

This creates an audit trail from "why we built it" to "how we know it works."

## CI/CD Integration

### Spec Validation in CI

Add a CI step that validates spec completeness before allowing merges:

```yaml
- name: Validate Specs
  run: |
    # Check that all specs have required files
    for dir in specs/*/; do
      if [ -d "$dir" ] && [ "$(basename $dir)" != "_templates" ]; then
        test -f "$dir/requirements.md" || (echo "Missing requirements in $dir" && exit 1)
        test -f "$dir/design.md" || (echo "Missing design in $dir" && exit 1)
        test -f "$dir/tasks.md" || (echo "Missing tasks in $dir" && exit 1)
      fi
    done
```

### Test Gates

Enforce quality gates in your CI pipeline:

```yaml
- name: Run Tests
  run: pytest --cov=src --cov-report=term-missing --cov-fail-under=80

- name: Check for Spec-Test Alignment
  run: |
    # Verify test count matches task expectations
    pytest --collect-only -q | tail -1
```
