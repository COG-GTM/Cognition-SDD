# Windsurf SDD Starter Kit

A production-ready starter kit for **Spec-Driven Development (SDD)** and **Test-Driven Development (TDD)** with Windsurf. Clone this repository to give your team a shared foundation of rules, workflows, memories, skills, and spec templates — ensuring every developer gets the same AI-assisted experience from day one.

## Why SDD + TDD?

Traditional AI-assisted coding often produces inconsistent results because each developer prompts differently and the AI lacks persistent context about team standards. This starter kit solves that by:

- **Specs as the single source of truth** — Every feature starts with a specification that drives requirements, design, tasks, and tests before any code is written
- **Tests as proof of correctness** — TDD ensures every line of code is demanded by a test, providing machine-verifiable proof that the system works
- **Rules enforce standards automatically** — Coding standards are encoded as Windsurf rules that Cascade follows on every interaction
- **Workflows automate process** — Repeatable processes like spec creation, TDD cycles, and code reviews are defined once and run consistently
- **Context travels with the repo** — Memories, rules, and workflows are committed to Git, so every team member gets the same Cascade experience

## Quick Start

### Prerequisites

- Python 3.11+ with the `venv` module (on Debian/Ubuntu: `sudo apt install python3-venv`)
- Windsurf IDE
- Git

### Setup

```bash
git clone https://github.com/COG-GTM/Cognition-SDD.git
cd Cognition-SDD/windsurf   # or the directory you copied windsurf/ into
python3 -m venv .venv          # on Windows: python -m venv .venv
source .venv/bin/activate      # on Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

### Run Tests

```bash
pytest
```

### Run the Reference API

```bash
uvicorn src.main:app --reload
```

Visit http://localhost:8000/docs for interactive API documentation. The task endpoints are under `/api/v1/tasks`.

### Open in Windsurf

Open the project directory in Windsurf. Cascade will automatically load all rules, memories, and workflows.

## Repository Structure

```
windsurf-sdd-starter/
├── .windsurf/                    # Windsurf configuration (auto-loaded by Cascade)
│   ├── rules/                    # Team coding standards
│   │   ├── code-standards.md     # General code quality rules
│   │   ├── testing-standards.md  # TDD process and test conventions
│   │   ├── security-standards.md # Security requirements
│   │   └── sdd-process.md       # The SDD methodology
│   ├── workflows/                # Reusable automation
│   │   ├── spec-to-code.md      # Full SDD pipeline (idea → tested code)
│   │   ├── tdd-cycle.md         # Red-green-refactor for a single task
│   │   ├── legacy-modernize.md  # Context-capture and rebuild
│   │   ├── pr-review.md         # Structured code review
│   │   ├── context-doc.md       # Generate codebase context documents
│   │   └── wiki-gen.md          # Auto-generate project wiki
│   ├── memories/                 # Persistent project context
│   │   ├── project-context.md   # What this project is and how it's organized
│   │   └── architecture-decisions.md  # ADRs
│   └── skills/                   # Reusable task capabilities
│       ├── create-spec.md       # Create new spec from templates
│       ├── run-tests.md         # Run tests with coverage reporting
│       └── validate-spec.md     # Validate spec completeness
├── specs/                        # SDD specifications
│   ├── _templates/               # Blank templates for new features
│   │   ├── requirements.md      # EARS-format requirements template
│   │   ├── design.md            # Technical design template
│   │   ├── tasks.md             # Task breakdown template
│   │   └── implementation-log.md # Progress tracking template
│   └── example-task-tracker-api/ # Completed reference spec
│       ├── requirements.md
│       ├── design.md
│       ├── tasks.md
│       └── implementation-log.md
├── src/                          # Application source code
│   ├── api/                      # HTTP endpoint definitions
│   ├── models/                   # Data models and validation
│   ├── repositories/             # Data access layer
│   ├── services/                 # Business logic
│   └── main.py                   # Application entry point
├── tests/                        # Test suites
│   ├── unit/                     # Isolated unit tests
│   │   ├── test_models.py       # Data model validation tests
│   │   ├── test_repository.py   # Repository CRUD tests
│   │   └── test_service.py      # Business logic + status transition tests
│   └── integration/              # API-level integration tests
│       └── test_api.py          # HTTP endpoint tests
├── docs/                         # Documentation
│   ├── 01-getting-started.md    # Setup and first workflow
│   ├── 02-advanced-sdd.md      # Advanced techniques
│   └── 03-workflow-reference.md # All workflows and skills
├── pyproject.toml                # Python project configuration
└── README.md                     # This file
```

## The SDD Pipeline

Every feature follows this pipeline:

```
1. Spec Init       → Create spec directory from templates
2. Requirements    → Define what to build (EARS format, testable, traceable)
3. Design          → Define how to build it (architecture, data models, APIs)
4. Tasks           → Break it into small, ordered, implementable units
5. TDD             → For each task: write test → make it pass → refactor
6. Verification    → All tests pass, coverage met, spec fully implemented
```

### What Makes This Different

| Traditional Approach | SDD + TDD with Windsurf |
|---------------------|------------------------|
| Developer prompts AI with vague instructions | Spec defines exactly what to build |
| Each developer gets different AI output | Rules ensure consistent output for everyone |
| Standards exist in a wiki nobody reads | Standards are rules that Cascade follows automatically |
| Tests written after code (if at all) | Tests written first — code is driven by tests |
| Context lost between sessions | Memories persist context across sessions |
| Onboarding takes weeks | Clone repo, open in Windsurf, start building |

## Available Workflows

| Workflow | Purpose | When to Use |
|----------|---------|-------------|
| `spec-to-code` | Full SDD pipeline | Starting a new feature |
| `tdd-cycle` | Red-green-refactor | Implementing a single task |
| `legacy-modernize` | Context-capture and rebuild | Modernizing legacy systems |
| `pr-review` | Structured code review | Reviewing code before merge |
| `context-doc` | Generate context documents | Documenting existing codebases |
| `wiki-gen` | Auto-generate wiki | Creating/updating documentation |

## Reference Implementation

The `specs/example-task-tracker-api/` directory contains a completed spec that drove the reference implementation in `src/`. This is a Task Tracker REST API that shows:

- **Requirements** in EARS format with acceptance criteria
- **Design** with data models, API contracts, and traceability matrix
- **Tasks** decomposed with dependencies and test cases
- **Implementation** following TDD with full test coverage

The reference implementation includes:
- 6 completed spec tasks
- 77 tests (all passing)
- 98%+ code coverage
- Full traceability from requirements → design → tasks → tests → code

## Customizing for Your Team

### Add Team-Specific Rules

Create new Markdown files in `.windsurf/rules/`:

```markdown
# your-team-standards.md

## API Standards
- All endpoints must include correlation IDs
- Response times must be under 200ms for read operations
- All data changes must be audit-logged
```

### Add Domain-Specific Workflows

Create new Markdown files in `.windsurf/workflows/` for your team's common processes.

### Share Across Projects

Rules, workflows, and memories are just Markdown files committed to Git. Copy them to other repositories to share standards across your organization.

## Documentation

- [Getting Started](docs/01-getting-started.md) — Setup, first run, and first workflow
- [Advanced SDD Practices](docs/02-advanced-sdd.md) — Custom rules, property-based testing, legacy modernization, CI/CD
- [Workflow Reference](docs/03-workflow-reference.md) — Detailed guide to all workflows and skills

## License

MIT
