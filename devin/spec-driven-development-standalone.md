
## Overview

Spec-Driven Development (SDD) is a methodology that inverts the traditional relationship between specifications and code. Instead of specifications serving as guides for implementation, they become executable artifacts that generate code. With Devin, you can implement SDD systematically across your organization to achieve:

- **Fewer integration bugs** through explicit specifications and contracts
- **Consistent architecture** enforced by constitutional principles
- **Faster iteration** by separating WHAT from HOW
- **Better alignment** between product intent and implementation
- **Reusable knowledge** captured in versioned specifications

This guide explains how to implement SDD with Devin, whether you're starting fresh or migrating from partial SDD practices.

<Note>This guide is based on [GitHub's spec-kit](https://github.com/github/spec-kit) methodology, adapted specifically for Devin workflows. Note: We were unable to access the Windsurf Reddit post due to network restrictions, so this guidance focuses on spec-kit's documented practices and Devin's capabilities.</Note>

## The Four-Layer Operating Model

Implementing SDD with Devin requires thinking across four layers:

### Layer 1: Organizational Policy
Define when and where SDD is required, establish your constitutional principles, and set governance expectations.

### Layer 2: Repository Structure & Tooling
Set up the directory structure, templates, and files that embody SDD in each repository.

### Layer 3: Devin Configuration
Configure Knowledge, Playbooks, and DeepWiki to make Devin an effective SDD participant.

### Layer 4: Day-to-Day Workflows
Define session types, PR gates, and review processes that operationalize SDD.


## Quick Start: Two Approaches to SDD with Devin

You can implement SDD with Devin using two approaches, depending on your team's needs:

### Approach 1: Conversational (Quick Start)

**Best for:** First experiments, demos, small teams, proof-of-concept

**How it works:** Give Devin plain instructions for each phase, without setting up playbooks.

**Setup (one-time per repo):**
```bash
# Install spec-kit CLI (optional, for bootstrapping)
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git

# Initialize in your repo
cd your-repo
specify init . --here --force --ai windsurf

# Commit the generated .specify/ directory
git add .specify/
git commit -m "Add spec-kit structure"
```

**For each feature/ticket:**

**Step 0 - Create Constitution (once per repo):**
```
In this repo we follow Spec-Driven Development using spec-kit.

Read the contents of .specify/memory/ and .specify/templates/.

Create or update a project constitution file at .specify/memory/constitution.md that encodes:
- Supported languages/stacks
- Testing/coverage expectations
- Security and compliance requirements
- Performance / SLO constraints

Summarize the constitution back to me, then commit it.
```

**Step 1 - Create Specification:**
```
Before touching code, create a spec file at .specify/specs/<feature-id>-<name>/spec.md.

The spec must include:
- Problem statement
- User stories / scenarios
- In-scope / out-of-scope
- Acceptance criteria and measurable checks

Do not implement until I've reviewed this spec.
```

**Step 2 - Create Technical Plan:**
```
Create a technical implementation plan at .specify/specs/<feature-id>-<name>/plan.md based on the spec.

The plan should cover:
- High-level architecture / key components
- Changes by module/file
- Data model or schema changes
- Testing strategy (unit, integration, E2E)
- Rollout / migration notes (flags, backfills, rollback)
```

**Step 3 - Generate Task List:**
```
Create a markdown task list at .specify/specs/<feature-id>-<name>/tasks.md derived from the plan.

Use checkboxes, one task per concrete change, for example:
- [ ] Update API handler X to support field Y
- [ ] Add DB migration to create column Z
- [ ] Add tests A/B/C

Each task should reference the relevant section in the spec or plan.
```

**Step 4 - Implement:**
```
Work through .specify/specs/<feature-id>-<name>/tasks.md in order.

For each task:
1. Make the code or config changes
2. Add/update tests
3. Run the test suite
4. Mark the task as [x] when done

When all tasks pass and tests are green, open a PR that links:
- The spec file
- The plan file
- The task list file
```

**Pros:**
- Low ceremony, easy to understand
- No need to set up playbooks or Knowledge
- Great for "try before you buy"

**Cons:**
- Every engineer must remember the exact flow
- No machine-enforced phase boundaries
- Easy to slip back into "vibe coding"
- Can't update the process in one place

### Approach 2: Playbook-Based (Production Scale)

**Best for:** Organization-wide rollout, multiple teams, long-term adoption

**How it works:** Set up Devin-specific features (Knowledge, Playbooks, DeepWiki) once, then use them for all SDD work.

**Setup (one-time):**
1. Set up `.specify/` structure in repos (using `specify init` or manual setup)
2. Create 4 Devin playbooks (see Layer 3 below)
3. Create Devin Knowledge items for SDD policies
4. Add `.devin/wiki.json` to surface specs in DeepWiki

**For each feature/ticket:**
1. Start Devin session → Attach "SDD: Create Feature Specification" playbook
2. After spec approval → New session → "SDD: Create Implementation Plan" playbook
3. After plan approval → New session → "SDD: Generate Task List" playbook
4. After tasks approval → New session → "SDD: Implement Tasks" playbook

**Pros:**
- Consistent behavior across all engineers
- Forbidden Actions prevent phase violations
- Knowledge auto-recalls SDD policies
- DeepWiki surfaces specs/ prominently
- Update process once, applies everywhere

**Cons:**
- More upfront setup (30-60 minutes)
- Requires understanding Devin's features

### Recommended Path

**Week 1-2:** Use Approach 1 (Conversational) for first 2-3 features to validate SDD
**Week 3-4:** Set up Approach 2 (Playbooks) once the team likes it
**Week 5+:** Playbooks become the default, conversational as fallback

---

## Layer 1: Organizational Policy

### Establish Your Constitution

The constitution is a set of immutable architectural principles that govern how specifications become code. Based on spec-kit's approach, your constitution should define:

**Core Articles to Consider:**
- **Library-First Principle**: Features begin as standalone libraries
- **CLI Interface Mandate**: All functionality must be accessible via text-based interfaces
- **Test-First Imperative**: No code before tests (non-negotiable)
- **Simplicity Gates**: Maximum project count, no future-proofing
- **Anti-Abstraction Rules**: Use frameworks directly, avoid unnecessary layers
- **Integration-First Testing**: Prefer real databases over mocks

**For Organizations Starting Fresh (Greenfield):**
1. Fork [github/spec-kit](https://github.com/github/spec-kit) into your organization
2. Adapt `memory/constitution.md` to your technology stack and constraints
3. Add organization-specific principles (cloud providers, security requirements, etc.)
4. Store in a central "sdd-handbook" repo or platform repo
5. Decide scope: Which services/features require SDD? (Start with core services, expand gradually)

**For Organizations with Partial SDD (Migration):**
1. Inventory existing specification artifacts:
   - Protocol documentation (e.g., `docs/json-protocol.md`)
   - OpenAPI generation scripts
   - Contract testing infrastructure
2. Create a constitution that formalizes your existing practices
3. Document what's already working and what needs improvement
4. Update development workflow docs to reference the constitution

### Define SDD Scope

Not all work needs full SDD rigor. Consider:

**Minimal Viable Scope:**
- New major features in core services
- API contract changes
- Architecture-significant changes

**Full Scope:**
- All services and features
- Bug fixes that require design decisions
- Refactoring work

---

## Layer 2: Repository Structure & Tooling

### Canonical Directory Structure

Each repository using SDD should have:

```
your-repo/
├── memory/
│   └── constitution.md          # Local constitution or reference to central one
├── specs/
│   ├── 001-feature-name/
│   │   ├── spec.md             # WHAT and WHY (requirements, user stories)
│   │   ├── plan.md             # HOW (technical implementation)
│   │   ├── tasks.md            # Actionable task list
│   │   ├── data-model.md       # (Optional) Entity definitions
│   │   ├── contracts/          # (Optional) API contracts, schemas
│   │   └── quickstart.md       # (Optional) Key validation scenarios
│   ├── 002-another-feature/
│   │   └── ...
│   └── template/               # Template files for new features
│       ├── spec.md
│       └── plan.md
├── .devin/
│   └── wiki.json               # Steer DeepWiki generation
├── docs/
│   └── sdd-overview.md         # Repo-specific SDD guide
└── SPEC-DRIVEN.md              # (Optional) Quick reference
```

### Setting Up Templates

**If you can use the spec-kit CLI** (where Devin's VM allows package installation):
```bash
# Install specify CLI
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git

# Initialize a project (creates templates and structure)
specify init your-project --ai devin
```

**If CLI is not available** (manual setup):
1. Download templates from your spec-kit fork:
   - `templates/spec.md` → `specs/template/spec.md`
   - `templates/plan.md` → `specs/template/plan.md`
   - `memory/constitution.md` → `memory/constitution.md`
2. Have Devin bootstrap new features by copying these templates

### Create Repo-Level Documentation

Add `docs/sdd-overview.md` or `SPEC-DRIVEN.md`:

```markdown
# Spec-Driven Development in This Repo

## Overview
This repository follows Spec-Driven Development. All features begin with specifications before implementation.

## Structure
- `memory/constitution.md`: Our architectural principles
- `specs/<feature-id>-<name>/`: Feature specifications and plans
- See our [SDD handbook](link-to-central-docs) for full methodology

## Workflow
1. Create spec: Use `sdd_create_spec` playbook
2. Review spec: PM/architect approval required
3. Create plan: Use `sdd_create_plan` playbook
4. Review plan: Technical review required
5. Implement: Use `sdd_implement_tasks` playbook

## Key Rules
- Never implement code without an approved spec and plan
- Always read `memory/constitution.md` before SDD work
- Mark ambiguities with `[NEEDS CLARIFICATION]`
- Test-first: contracts and tests before implementation
```

---

## Layer 3: Devin Configuration

### Knowledge: Organization-Level Context

Create Knowledge items that Devin will automatically recall when relevant.

**Example: "SDD with Devin – Organizational Policy"**

**Trigger Description:** `spec-driven development, spec-kit, SDD, feature specifications, implementation planning`

**Content:**
```
Our organization follows Spec-Driven Development (SDD). Key principles:

1. ALWAYS read memory/constitution.md before starting SDD work
2. Specifications (spec.md) define WHAT and WHY - never mention specific frameworks or implementation details
3. Plans (plan.md) define HOW - include technology choices with rationale
4. Never write implementation code without approved spec.md and plan.md
5. Use [NEEDS CLARIFICATION: question] markers for ambiguities - never guess
6. Test-first is non-negotiable: write tests before implementation code
7. All SDD artifacts live in specs/<feature-id>-<name>/ directories

When asked to work on a feature, first check if specs/<feature-id>/ exists. If not, use the sdd_create_spec playbook.
```

**Pinning Strategy:**
- Pin to **all repos** if SDD is organization-wide
- Pin to **specific repos** for pilot programs
- Use **no pinning** for optional reference

**For Migration Teams (migration):**

Add specific Knowledge for existing practices:

**Trigger Description:** `API contracts, OpenAPI, protocol changes, WebSocket`

**Content:**
```
This codebase has existing specification practices:
- docs/json-protocol.md: WebSocket protocol definitions
- OpenAPI generation: audrey-backend/scripts/generate_openapi.py
- Contract validation: validate_openapi_endpoints.py

When working on API changes:
1. Update the relevant protocol/OpenAPI documentation FIRST
2. Create or update specs/<feature-id>/spec.md referencing these docs
3. Ensure contract tests exist before implementation
4. Run validation scripts after changes
```

### Playbooks: Phase-Specific Workflows

Create four core playbooks for SDD phases. Each playbook should be saved as a `.devin.md` file or created via the Playbooks UI.

#### Playbook 1: Create Specification

**Title:** `SDD: Create Feature Specification`

**Content:**
```markdown
# SDD Phase 1: Create Feature Specification

## Overview
Create a feature specification that defines WHAT users need and WHY, without specifying HOW to implement it.

## What's Needed From User
- High-level feature description
- Business context and goals
- Any known constraints (performance, security, compliance)

## Procedure
1. Read `memory/constitution.md` to understand our architectural principles
2. Determine the next feature number by scanning `specs/` directory (e.g., if 002 exists, use 003)
3. Create a new branch: `feature/spec-<feature-id>-<slug>` (e.g., `feature/spec-003-chat-system`)
4. Create directory: `specs/<feature-id>-<slug>/`
5. Copy `specs/template/spec.md` to `specs/<feature-id>-<slug>/spec.md`
6. Fill in the specification template with:
   - Feature overview and business goals
   - User stories with acceptance criteria
   - Non-functional requirements (performance, security, etc.)
   - Success metrics
7. Mark ALL ambiguities with `[NEEDS CLARIFICATION: specific question]`
8. Create a list of clarification questions for the user
9. Commit only the spec.md file and create a PR
10. In the PR description, include:
    - Link to the spec file
    - Summary of what the feature does
    - List of clarification questions (if any)

## Specifications
- The spec.md file must exist in `specs/<feature-id>-<slug>/`
- The spec must use the template structure
- All ambiguities must be marked with `[NEEDS CLARIFICATION]`
- PR must only touch files in `specs/` directory - no code changes

## Advice and Pointers
- Focus on WHAT users need and WHY they need it
- Do NOT mention specific technologies, frameworks, or implementation approaches
- Think in terms of user outcomes, not technical solutions
- If the user's description is vague, ask clarifying questions rather than making assumptions
- Use concrete examples in user stories to make requirements testable

## Forbidden Actions
- Do NOT edit any source code files
- Do NOT edit test files
- Do NOT edit infrastructure or configuration files
- Do NOT mention specific frameworks, libraries, or technologies in spec.md
- Do NOT implement anything - this is specification only
```

#### Playbook 2: Create Implementation Plan

**Title:** `SDD: Create Implementation Plan`

**Content:**
```markdown
# SDD Phase 2: Create Implementation Plan

## Overview
Create a technical implementation plan that defines HOW to build the feature described in an approved specification.

## What's Needed From User
- Path to approved spec.md file (e.g., `specs/003-chat-system/spec.md`)
- Technology preferences or constraints (if any)

## Procedure
1. Read `memory/constitution.md` to understand our architectural principles
2. Read the approved `specs/<feature-id>/spec.md` file thoroughly
3. Verify the spec has no remaining `[NEEDS CLARIFICATION]` markers - if it does, stop and notify the user
4. Copy `specs/template/plan.md` to `specs/<feature-id>/plan.md`
5. Fill in the implementation plan template with:
   - Technology stack choices with rationale
   - Architecture and component design
   - Data models and schemas
   - API contracts and interfaces
   - Testing strategy
   - Implementation phases
6. Check each constitutional gate (Simplicity, Anti-Abstraction, Integration-First)
7. If any gate fails, document the justification in "Complexity Tracking" section
8. Create supporting documents as needed:
   - `data-model.md`: Entity definitions and relationships
   - `contracts/`: API specifications, schemas, event definitions
   - `quickstart.md`: Key validation scenarios
9. Commit only files in `specs/<feature-id>/` directory and create a PR
10. In the PR description, include:
    - Link to the spec that this plan implements
    - Summary of key technical decisions
    - Any constitutional gate violations and their justifications

## Specifications
- The plan.md must exist in `specs/<feature-id>/`
- All technical decisions must trace back to specific requirements in spec.md
- Constitutional gates must be checked and documented
- PR must only touch files in `specs/` directory - no code changes

## Advice and Pointers
- Map each technical decision back to specific requirements in the spec
- Prefer simple, proven technologies over novel ones
- Follow the constitution strictly - document any violations
- Think about testability: how will we verify each requirement?
- Consider the test-first order: contracts → tests → implementation

## Forbidden Actions
- Do NOT edit any source code files
- Do NOT edit test files (tests come in the implementation phase)
- Do NOT edit infrastructure or configuration files
- Do NOT proceed if spec.md has `[NEEDS CLARIFICATION]` markers
- Do NOT add speculative features not in the spec
```

#### Playbook 3: Generate Task List

**Title:** `SDD: Generate Task List`

**Content:**
```markdown
# SDD Phase 3: Generate Task List

## Overview
Generate an actionable task list from an approved implementation plan.

## What's Needed From User
- Path to approved plan.md file (e.g., `specs/003-chat-system/plan.md`)

## Procedure
1. Read `specs/<feature-id>/plan.md` thoroughly
2. Read any supporting documents:
   - `specs/<feature-id>/data-model.md`
   - `specs/<feature-id>/contracts/`
   - `specs/<feature-id>/quickstart.md`
3. Create `specs/<feature-id>/tasks.md` with:
   - Numbered task list derived from the plan
   - Mark parallelizable tasks with `[P]`
   - Group tasks into phases (contracts, tests, implementation)
   - Specify file creation order (contracts → tests → source)
4. Ensure tasks follow test-first order:
   - Phase 1: Create contracts and API specifications
   - Phase 2: Create test files (contract → integration → e2e → unit)
   - Phase 3: Create source files to make tests pass
5. Mark dependencies between tasks
6. Commit tasks.md and create a PR (or add to existing plan PR)
7. In the PR description, include:
   - Link to the plan this implements
   - Number of tasks and estimated phases
   - Which tasks can be parallelized

## Specifications
- The tasks.md file must exist in `specs/<feature-id>/`
- Tasks must be specific and actionable
- Test-first order must be enforced
- Parallelizable tasks must be marked with `[P]`

## Advice and Pointers
- Break down the plan into concrete, verifiable tasks
- Each task should be completable in one focused work session
- Group related tasks together
- Ensure contracts and tests are created before implementation
- Mark tasks that have no dependencies as `[P]` for parallel execution

## Forbidden Actions
- Do NOT edit any source code files
- Do NOT edit test files
- Do NOT create tasks that violate the constitution
- Do NOT skip the test-first ordering
```

#### Playbook 4: Implement Tasks

**Title:** `SDD: Implement Tasks`

**Content:**
```markdown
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
```

### DeepWiki: Surfacing SDD Documentation

Create `.devin/wiki.json` in each repository to ensure DeepWiki surfaces SDD artifacts:

```json
{
  "repo_notes": [
    {
      "content": "This repository follows Spec-Driven Development (SDD). All feature specifications live in specs/ directory. The memory/constitution.md file contains our architectural principles. When documenting this codebase, prioritize explaining how specs/ maps to actual implementation.",
      "author": "Engineering Team"
    },
    {
      "content": "Key directories: specs/ contains feature specifications and plans, memory/ contains the constitution, contracts/ may contain API specifications. These should be prominently featured in the wiki.",
      "author": "Engineering Team"
    }
  ],
  "pages": [
    {
      "title": "SDD Overview",
      "purpose": "Explain how this repository uses Spec-Driven Development, where specifications live, and how to contribute"
    },
    {
      "title": "Feature Specifications",
      "purpose": "Document the specs/ directory structure and link to key feature specifications"
    },
    {
      "title": "Architectural Constitution",
      "purpose": "Explain the principles in memory/constitution.md and how they guide development"
    }
  ]
}
```

---

## Layer 4: Day-to-Day Workflows

### Session Types

Define standard session types that correspond to SDD phases:

#### Spec Session
**Purpose:** Create or update feature specifications

**When to use:** Starting a new feature or updating requirements

**What the user provides:**
- Feature description and business context
- Playbook: `SDD: Create Feature Specification`

**What Devin produces:**
- New or updated `specs/<feature-id>/spec.md`
- List of clarification questions
- PR containing only spec changes

**Done looks like:**
- PR with spec.md changes
- PR description links to the spec file
- Clarification questions listed (if any)

#### Plan Session
**Purpose:** Create technical implementation plan

**When to use:** After spec is approved

**What the user provides:**
- Path to approved spec.md
- Technology preferences (if any)
- Playbook: `SDD: Create Implementation Plan`

**What Devin produces:**
- `specs/<feature-id>/plan.md`
- Supporting docs (data-model.md, contracts/, etc.)
- PR containing only planning documents

**Done looks like:**
- PR with plan.md and supporting docs
- PR description links to spec and explains key decisions
- Constitutional gates documented

#### Tasks Session
**Purpose:** Generate actionable task list

**When to use:** After plan is approved

**What the user provides:**
- Path to approved plan.md
- Playbook: `SDD: Generate Task List`

**What Devin produces:**
- `specs/<feature-id>/tasks.md`
- PR (or addition to plan PR)

**Done looks like:**
- tasks.md with numbered, actionable tasks
- Parallelizable tasks marked with `[P]`
- Test-first order enforced

#### Implementation Session
**Purpose:** Implement a subset of tasks

**When to use:** After tasks are approved

**What the user provides:**
- Path to approved tasks.md
- Which tasks to implement (e.g., "tasks 1-4")
- Playbook: `SDD: Implement Tasks`

**What Devin produces:**
- Implementation code following test-first approach
- Updated tasks.md with completion status
- PR with code changes

**Done looks like:**
- PR with code, tests, and updated tasks.md
- PR description links to spec/plan/tasks
- All tests passing
- Linting and type checking passing

#

## Optional: Working with Windsurf for Spec/Plan Authoring

Since spec-kit natively supports Windsurf and Cognition owns both Windsurf and Devin, you can use them together in a complementary workflow:

### The Split Workflow

**Windsurf: Inner Loop (Spec & Plan Authoring)**
- Engineers use Windsurf locally in their IDE
- Windsurf has native spec-kit slash commands: `/speckit.constitution`, `/speckit.specify`, `/speckit.plan`, `/speckit.tasks`
- These commands are optimized for interactive spec/plan creation with human collaboration
- Specs and plans are committed to Git

**Devin: Outer Loop (Implementation & Delivery)**
- Devin reads the committed specs/plans from Git
- Uses SDD playbooks (or conversational instructions) to implement against the spec
- Executes tasks, runs tests, manages PRs
- Keeps specs, tests, and code in sync

### How to Set It Up

**1. Install Windsurf locally** (for engineers authoring specs/plans)
```bash
# Download from https://windsurf.com/
# Windsurf will automatically detect .specify/ structure
```

**2. Initialize spec-kit for Windsurf**
```bash
cd your-repo
specify init . --here --force --ai windsurf
git add .windsurf/ .specify/
git commit -m "Add spec-kit for Windsurf"
```

**3. Configure Devin** (for implementation)
- Create the 4 SDD playbooks in Devin
- Add Knowledge items for SDD policies
- Devin will read specs from `.specify/specs/` that Windsurf created

### Example Workflow

**Phase 1-2: Spec & Plan (Windsurf)**
```bash
# Engineer opens Windsurf in the repo
# Uses /speckit.specify to create spec interactively
# Uses /speckit.plan to create technical plan
# Commits to Git and opens PR for review
```

**Phase 3-4: Tasks & Implementation (Devin)**
```bash
# After spec/plan approval, start Devin session
# Devin reads approved spec/plan from Git
# Use "SDD: Generate Task List" playbook
# Use "SDD: Implement Tasks" playbook
# Devin creates implementation PR
```

### Benefits of the Split

- **Leverage native tooling**: Windsurf's slash commands are purpose-built for spec-kit
- **Human-AI collaboration**: Specs/plans benefit from interactive refinement in IDE
- **Autonomous execution**: Devin excels at systematic implementation
- **Clear handoff**: Git commits are the integration point
- **Tool specialization**: Each tool does what it's best at

### When to Use This Split

**Use Windsurf + Devin split when:**
- Engineers prefer IDE-based spec authoring
- Specs require significant human input and iteration
- You want to leverage spec-kit's native Windsurf integration
- Teams are comfortable with multiple tools

**Use Devin-only when:**
- You want a single tool for the entire workflow
- Specs can be created from ticket descriptions
- Simplicity is more important than tool specialization
- Engineers don't have Windsurf installed

<Note>The Windsurf + Devin split is optional. Both tools can handle the full SDD workflow independently. Choose based on your team's preferences and constraints.</Note>


## Preventing Premature Implementation

**Playbook-Level Safeguards:**
- Spec and Plan playbooks explicitly forbid touching source code
- Implementation playbook requires reading spec/plan/tasks first

**PR and CI Gates:**
- Separate PR types: "Spec PR" vs "Implementation PR"
- PR templates require links to spec/plan/tasks
- Optional CI check: Fail if code PR doesn't reference a spec
- Optional CI check: Fail if `specs/<feature-id>/` is missing for feature work

**Cultural Rules:**
- Product/architecture sign-off on spec/plan PRs, not code PRs
- Code reviews verify alignment with approved plan
- "No spec, no code" policy

**Example PR Template for Implementation:**
```markdown
## Feature Specification
- Spec: `specs/XXX-feature-name/spec.md`
- Plan: `specs/XXX-feature-name/plan.md`
- Tasks: `specs/XXX-feature-name/tasks.md`

## Tasks Implemented
- [x] Task 1: Description
- [x] Task 2: Description
- [ ] Task 3: (not in this PR)

## Testing
- [ ] All tests pass
- [ ] Linting passes
- [ ] Type checking passes

## Constitutional Compliance
- [ ] Follows test-first approach
- [ ] Aligns with approved plan
- [ ] No constitutional violations
```

---

## Migration Path for Partial SDD Teams

If your team already has some SDD practices (like your organization with their protocol docs and OpenAPI generation), follow this migration path:

### Step 1: Inventory Existing Artifacts

Create a spreadsheet or document listing:
- Existing specification documents (protocol docs, API specs, etc.)
- Code generation scripts (OpenAPI generators, etc.)
- Contract testing infrastructure
- Development workflow documentation

### Step 2: Map to SDD Structure

For each major feature or service:
1. Create `specs/<feature-id>/spec.md` that **references** existing docs rather than duplicating them
2. Example:
   ```markdown
   # Feature: WebSocket Chat Protocol
   
   ## Overview
   Real-time chat using WebSocket protocol.
   
   ## Detailed Protocol Specification
   See `docs/json-protocol.md` for complete WebSocket message definitions.
   
   ## User Stories
   [Add user stories here]
   ```

### Step 3: Wrap Process Around Existing Artifacts

1. Move or link OpenAPI definitions into `specs/<feature-id>/contracts/`
2. Document codegen scripts in `specs/<feature-id>/plan.md`
3. Update development workflow docs to introduce spec review gates

### Step 4: Update Development Workflow

Modify your existing `docs/development-workflow.md` (or equivalent):
- Add "Specification Review" as a required step before implementation
- Reference the SDD playbooks
- Explain where specs live and who reviews them

### Step 5: Pilot and Expand

1. Choose 2-3 services for SDD pilot
2. Apply full SDD workflow to new features in those services
3. Gather feedback and refine
4. Expand to more services gradually

### Step 6: Gradual Adoption

You don't need to "rewrite everything":
- New features: Full SDD from day one
- Existing features being modified: Add spec/plan retroactively
- Stable features: Leave as-is until next major change

---

## Appendix: Example Artifacts

### Example Knowledge Item

**Title:** SDD with Devin – Org Policy

**Trigger Description:** `spec-driven development, spec-kit, SDD, feature specifications, implementation planning, specs directory`

**Content:**
```
Our organization follows Spec-Driven Development (SDD). Key principles:

1. ALWAYS read memory/constitution.md before starting SDD work
2. Specifications (spec.md) define WHAT and WHY - never mention specific frameworks or implementation details
3. Plans (plan.md) define HOW - include technology choices with rationale
4. Never write implementation code without approved spec.md and plan.md
5. Use [NEEDS CLARIFICATION: question] markers for ambiguities - never guess
6. Test-first is non-negotiable: write tests before implementation code
7. All SDD artifacts live in specs/<feature-id>-<name>/ directories

When asked to work on a feature, first check if specs/<feature-id>/ exists. If not, use the sdd_create_spec playbook.

Directory structure:
- specs/<feature-id>/spec.md: Requirements and user stories
- specs/<feature-id>/plan.md: Technical implementation approach
- specs/<feature-id>/tasks.md: Actionable task list
- specs/<feature-id>/contracts/: API contracts and schemas
- memory/constitution.md: Architectural principles
```

**Pinned Repos:** (Select all repos where SDD applies)

**Shared in Org:** Yes

### Example .devin/wiki.json

```json
{
  "repo_notes": [
    {
      "content": "This repository follows Spec-Driven Development (SDD). All feature specifications live in specs/ directory with subdirectories for each feature. The memory/constitution.md file contains our architectural principles that govern all development. When documenting this codebase, prioritize explaining how specs/ maps to actual implementation and highlight the relationship between specifications and code.",
      "author": "Engineering Team"
    },
    {
      "content": "Key SDD directories: specs/ contains feature specifications (spec.md), implementation plans (plan.md), and task lists (tasks.md). The contracts/ subdirectories contain API specifications. The memory/ directory contains our constitution. These should be prominently featured in the wiki to help developers understand our development process.",
      "author": "Engineering Team"
    }
  ],
  "pages": [
    {
      "title": "SDD Overview",
      "purpose": "Explain how this repository uses Spec-Driven Development, the workflow phases (spec → plan → tasks → implementation), and how to contribute following SDD principles"
    },
    {
      "title": "Feature Specifications",
      "purpose": "Document the specs/ directory structure, list all feature specifications, and explain how to create new specs using our templates"
    },
    {
      "title": "Architectural Constitution",
      "purpose": "Explain the principles in memory/constitution.md including test-first development, simplicity gates, and anti-abstraction rules, with examples of how they guide development decisions"
    },
    {
      "title": "Implementation Plans",
      "purpose": "Document how technical implementation plans in specs/*/plan.md translate requirements into architecture, technology choices, and implementation phases"
    }
  ]
}
```

### Suggested Devin Section for AGENTS.md

Add this section to your spec-kit fork's `AGENTS.md`:

```markdown
## Devin

**Devin** is an AI software engineer that works through the Devin web application and API rather than as a local CLI tool. Devin operates in a full development environment with access to shell, editor, browser, and Git.

### Using Devin with Spec-Driven Development

When working in repositories that follow SDD:

1. **Always use SDD playbooks** instead of ad-hoc prompts:
   - `SDD: Create Feature Specification` for spec phase
   - `SDD: Create Implementation Plan` for planning phase
   - `SDD: Generate Task List` for task generation
   - `SDD: Implement Tasks` for implementation phase

2. **Before starting any feature work:**
   - Check if `specs/<feature-id>/` exists
   - Read `memory/constitution.md` to understand architectural principles
   - Verify spec and plan are approved before implementing

3. **Key rules for humans working with Devin:**
   - Never ask Devin to implement without an approved spec and plan
   - Review spec PRs before plan PRs, and plan PRs before code PRs
   - Use separate Devin sessions for each phase (spec → plan → tasks → implementation)
   - Provide clear task boundaries (e.g., "implement tasks 1-4")

4. **Devin-specific SDD features:**
   - **Knowledge**: Org-level SDD policies automatically recalled when relevant
   - **Playbooks**: Reusable SDD phase workflows with built-in guardrails
   - **DeepWiki**: Auto-generated documentation that surfaces specs/ and constitution

### Configuration

Devin's SDD configuration lives in three places:

- **Organization Knowledge**: SDD policies and principles (auto-recalled)
- **Playbooks**: Phase-specific workflows (selected per session)
- **Repository files**: `.devin/wiki.json` for DeepWiki steering

### Directory Structure

While Devin doesn't use a local command directory like other agents, you can optionally create `.devin/commands/` in your repositories for consistency. However, the primary integration points are Knowledge and Playbooks configured through the Devin web application.

### Best Practices

- Use separate Devin sessions for each SDD phase to maintain clear boundaries
- Always attach the appropriate playbook when starting a session
- Review Devin's output at each phase before proceeding to the next
- Keep specs and plans in version control alongside code
- Use PR templates that require links to spec/plan/tasks files
```

---

## Getting Started Checklist

### For Organizations Starting Fresh (your organization)

- [ ] Fork [github/spec-kit](https://github.com/github/spec-kit) to your organization
- [ ] Adapt `memory/constitution.md` for your stack and constraints
- [ ] Decide SDD scope (which services/features require SDD)
- [ ] Create organization-level Knowledge item for SDD policy
- [ ] Create the four SDD playbooks in Devin
- [ ] Choose 2-3 pilot repositories
- [ ] Set up directory structure in pilot repos (`memory/`, `specs/`, `.devin/`)
- [ ] Add `.devin/wiki.json` to pilot repos
- [ ] Create repo-level `docs/sdd-overview.md`
- [ ] Train team on SDD workflow and playbooks
- [ ] Run first spec session with Devin
- [ ] Establish PR review process for spec/plan/code
- [ ] Gather feedback and iterate
- [ ] Expand to more repositories

### For Organizations with Partial SDD (your organization)

- [ ] Inventory existing specification artifacts
- [ ] Map existing artifacts to SDD structure
- [ ] Create constitution that formalizes current practices
- [ ] Create organization-level Knowledge for existing practices
- [ ] Create the four SDD playbooks in Devin
- [ ] Choose 2-3 pilot services for full SDD
- [ ] Wrap existing artifacts in `specs/<feature-id>/` structure
- [ ] Update development workflow documentation
- [ ] Add `.devin/wiki.json` to pilot repos
- [ ] Run first full SDD cycle (spec → plan → tasks → implementation)
- [ ] Establish spec/plan review gates
- [ ] Gradually expand SDD to more services
- [ ] Retrofit specs for existing features as they're modified

---

## Troubleshooting

### "Devin is jumping straight to implementation"

**Solutions:**
- Ensure you're using the correct playbook for the phase
- Check that Forbidden Actions section explicitly prohibits code changes
- Use separate sessions for each phase
- Review PR to ensure only spec/plan files were touched

### "Specs are too implementation-focused"

**Solutions:**
- Review the spec template's guidance on WHAT vs HOW
- Add to Knowledge: "Specifications must not mention frameworks or technologies"
- Have Devin re-read the spec and remove implementation details
- Emphasize user outcomes and business value

### "Plans don't align with the constitution"

**Solutions:**
- Ensure Devin reads `memory/constitution.md` at start of plan session
- Add constitutional gates to the plan template
- Review violations in "Complexity Tracking" section
- Reject plans that violate constitution without justification

### "Tasks aren't following test-first order"

**Solutions:**
- Emphasize test-first order in the tasks playbook
- Review tasks.md before implementation
- Reject implementation PRs that don't follow Red-Green-Refactor
- Add CI check that tests exist before implementation

### "Team isn't adopting SDD"

**Solutions:**
- Start with a small pilot team
- Show success stories and metrics
- Make playbooks easy to use
- Provide training and documentation
- Get leadership buy-in
- Celebrate wins publicly

---

## Additional Resources

- [GitHub spec-kit repository](https://github.com/github/spec-kit)
- [Devin Knowledge documentation](/product-guides/knowledge)
- [Devin Playbooks documentation](/product-guides/creating-playbooks)
- [DeepWiki documentation](/work-with-devin/deepwiki)
- [Instructing Devin Effectively](/essential-guidelines/instructing-devin-effectively)

---

## Feedback and Support

This guide is based on spec-kit's methodology adapted for Devin. As you implement SDD in your organization:

- Share your learnings with the Devin team
- Suggest improvements to playbooks and workflows
- Report issues or gaps in the methodology
- Contribute back to spec-kit if you develop useful patterns

For support, contact your Devin customer success team or open a support ticket.
