# Workflow Reference

This document describes all available Windsurf workflows in this starter kit and how to use them.

## What Are Workflows?

Workflows are structured, multi-step processes defined as Markdown files in `.windsurf/workflows/`. They guide Cascade through complex tasks in a consistent, repeatable way. Think of them as runbooks that the AI follows.

## Available Workflows

### `/spec-to-code` — Full SDD Pipeline

**File**: `.windsurf/workflows/spec-to-code.md`

**Purpose**: Guides Cascade through the complete Spec-Driven Development pipeline from feature idea to tested, working code.

**When to use**: Starting a new feature from scratch.

**Steps**:
1. Initialize spec directory from templates
2. Define requirements in EARS format
3. Create technical design with traceability
4. Decompose into ordered, implementable tasks
5. Implement each task with TDD (red-green-refactor)
6. Verify completeness (all tests pass, coverage met)

**Example prompt**: "Use the spec-to-code workflow to build a user notification feature that sends alerts when tasks change status"

---

### `/tdd-cycle` — Red-Green-Refactor

**File**: `.windsurf/workflows/tdd-cycle.md`

**Purpose**: Guides Cascade through the TDD red-green-refactor cycle for a single task.

**When to use**: Implementing a specific task from a spec, or adding a single piece of functionality.

**Steps**:
1. Understand the task and its acceptance criteria
2. Write a failing test (Red)
3. Write minimum code to pass (Green)
4. Refactor while keeping tests green
5. Add edge case tests
6. Log progress

**Example prompt**: "Use the TDD cycle to implement the delete task endpoint from TASK-005"

---

### `/legacy-modernize` — Legacy App Modernization

**File**: `.windsurf/workflows/legacy-modernize.md`

**Purpose**: Guides Cascade through modernizing a legacy application using context-capture and rebuild.

**When to use**: Migrating or modernizing an existing legacy system.

**Steps**:
1. Discovery and context capture (business logic, data models, APIs, dependencies)
2. Gap analysis (preserve, improve, remove, add)
3. Generate modern SDD spec from legacy context
4. Build modern system with TDD
5. Parallel validation against legacy behavior
6. Migration execution

**Example prompt**: "Use the legacy modernization workflow to analyze and plan the migration of our existing task management system"

---

### `/pr-review` — Structured Code Review

**File**: `.windsurf/workflows/pr-review.md`

**Purpose**: Guides Cascade through a structured pull request review against team standards.

**When to use**: Reviewing code before merging.

**Steps**:
1. Spec traceability check (is the code covered by a spec?)
2. Test coverage review (are tests meaningful and sufficient?)
3. Code quality review (naming, structure, types, docs)
4. Security review (secrets, validation, auth)
5. Architecture review (patterns, dependencies, separation)
6. Generate review summary with recommendations

**Example prompt**: "Review this pull request using the PR review workflow"

---

### `/context-doc` — Context Document Generation

**File**: `.windsurf/workflows/context-doc.md`

**Purpose**: Generates comprehensive context documents for existing codebases.

**When to use**: Documenting an existing codebase, onboarding new team members, or preparing for modernization.

**Steps**:
1. Codebase survey (languages, frameworks, structure)
2. Architecture extraction (entry points, layers, data flow)
3. Data model documentation
4. API and interface inventory
5. Business logic map
6. Pattern recognition
7. Compile context document

**Example prompt**: "Generate a context document for the src/ directory"

---

### `/wiki-gen` — Self-Documenting Wiki

**File**: `.windsurf/workflows/wiki-gen.md`

**Purpose**: Generates and maintains a project wiki from code, specs, and documentation.

**When to use**: After completing a feature, before releases, or when onboarding new team members.

**Steps**:
1. Scan project artifacts (specs, code docs, tests, rules)
2. Generate wiki structure
3. Generate each page with cross-references
4. Validate completeness
5. Output to docs/wiki/

**Example prompt**: "Generate a project wiki using the wiki-gen workflow"

---

## Available Skills

### `/create-spec`

**File**: `.windsurf/skills/create-spec.md`

Creates a new spec directory from templates with placeholder values filled in.

**Usage**: "Create a spec for [feature-name]: [brief description]"

### `/run-tests`

**File**: `.windsurf/skills/run-tests.md`

Runs the test suite with coverage reporting and summarizes results.

**Usage**: "Run the tests and show me coverage"

### `/validate-spec`

**File**: `.windsurf/skills/validate-spec.md`

Validates that a spec is complete and well-formed before implementation.

**Usage**: "Validate the spec for [feature-name]"

---

## Creating Custom Workflows

To add a new workflow:

1. Create a Markdown file in `.windsurf/workflows/`
2. Define clear steps with expected inputs and outputs
3. Reference relevant rules and standards
4. Include example prompts for invoking the workflow
5. Commit to the repository so the whole team gets it

### Workflow Template

```markdown
# [Workflow Name]

This workflow guides Cascade through [purpose].

## Trigger

Invoke this workflow when [condition]. Usage: `/[workflow-name] [parameters]`

## Steps

### Step 1: [Step Name]
- [What to do]
- [Expected output]

### Step 2: [Step Name]
- [What to do]
- [Expected output]

## Output

At completion, the following artifacts exist:
- [List of outputs]
```
