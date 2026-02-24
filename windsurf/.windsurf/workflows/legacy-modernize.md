# Legacy Application Modernization Workflow

This workflow guides Cascade through the process of modernizing a legacy application using a "context-capture then rebuild" approach, which is more effective than incremental migration.

## Trigger

Invoke this workflow when modernizing legacy code. Usage: `/legacy-modernize [description of legacy system]`

## Philosophy

Legacy modernization is better served by understanding the existing system thoroughly and rebuilding with modern patterns, rather than trying to incrementally update old code. The existing system is the spec — we extract the spec, then build new.

## Steps

### Step 1: Discovery and Context Capture

Analyze the legacy system to create a comprehensive context document:

- **Business Logic Inventory**
  - What does the system do? Document every feature and workflow
  - What business rules are encoded in the code?
  - What are the inputs, outputs, and side effects?

- **Data Model Analysis**
  - Document all database schemas, tables, relationships
  - Identify data flows between components
  - Note any data integrity rules or constraints

- **API/Interface Inventory**
  - Document all endpoints, methods, parameters, responses
  - Note authentication/authorization patterns
  - Identify integration points with external systems

- **Dependency Map**
  - List all external dependencies and their versions
  - Identify deprecated or vulnerable libraries
  - Document infrastructure requirements

Output: `specs/[migration-name]/legacy-context.md`

### Step 2: Gap Analysis

Identify what changes between legacy and modern:

- What functionality should be preserved exactly?
- What should be improved or redesigned?
- What is no longer needed?
- What new capabilities are required?
- What compliance/security requirements have changed?

Output: `specs/[migration-name]/gap-analysis.md`

### Step 3: Generate Modern Spec

Using the legacy context and gap analysis, create a full SDD spec:

- Write modern requirements based on legacy behavior + new needs
- Design with modern architecture patterns (APIs, containers, cloud-native)
- Decompose into migration tasks with dependency order
- Include data migration strategy

Follow the standard SDD pipeline:
1. Requirements → `specs/[migration-name]/requirements.md`
2. Design → `specs/[migration-name]/design.md`
3. Tasks → `specs/[migration-name]/tasks.md`

### Step 4: Build with TDD

Implement the modern system using the TDD cycle:

- For each task, write tests that verify the behavior matches (or improves upon) the legacy system
- Use the legacy context document as the source of truth for expected behavior
- Build incrementally, validating each piece works

### Step 5: Parallel Validation

Before cutting over:

- Run both legacy and modern systems in parallel (if possible)
- Compare outputs for the same inputs
- Validate data migration accuracy
- Performance test the modern system against legacy baselines

### Step 6: Migration Execution

- Execute data migration scripts
- Switch traffic to the modern system
- Monitor for regressions
- Keep rollback plan ready

## Context Document Template

```markdown
# Legacy System Context: [System Name]

## Overview
- System name and version
- Original deployment date
- Primary purpose
- Current users/stakeholders

## Business Logic
[Detailed description of what the system does]

## Data Model
[Schema definitions, relationships, constraints]

## APIs and Interfaces
[Endpoint inventory with request/response shapes]

## Integration Points
[External systems, shared databases, message queues]

## Known Issues
[Bugs, technical debt, performance problems]

## Tribal Knowledge
[Undocumented behaviors, workarounds, gotchas]
```

## Key Principles

- **The legacy system is the requirements document** — study it thoroughly before building
- **Don't modernize what you don't understand** — if a behavior exists in legacy, understand WHY before deciding to keep or remove it
- **Test against legacy behavior** — write tests that verify the modern system produces the same results
- **Clean break over incremental patches** — it's faster to build new on solid foundations than to patch a crumbling structure
