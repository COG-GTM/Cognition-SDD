# Getting Started

This guide walks you through setting up the Windsurf SDD Starter Kit and running your first spec-driven, test-driven workflow.

## Prerequisites

- Python 3.11+ with the `venv` module (on Debian/Ubuntu: `sudo apt install python3-venv`)
- Windsurf IDE (with Cascade enabled)
- Git

## Setup

### 1. Clone the Repository

```bash
git clone https://github.com/COG-GTM/Cognition-SDD.git
cd Cognition-SDD/windsurf   # or the directory you copied windsurf/ into
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv      # on Windows: python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate     # Windows
```

### 3. Install Dependencies

```bash
pip install -e ".[dev]"
```

### 4. Run the Tests

Verify everything is working:

```bash
pytest
```

You should see all tests passing. This confirms the reference implementation is correctly set up.

### 5. Run the Reference API

```bash
uvicorn src.main:app --reload
```

Visit http://localhost:8000/docs to see the interactive API documentation. The task endpoints are under `/api/v1/tasks`.

## Open in Windsurf

Open the project directory in Windsurf. Cascade will automatically load:

- **Rules** from `.windsurf/rules/` — coding standards, testing standards, security standards, and the SDD process
- **Memories** from `.windsurf/memories/` — project context and architecture decisions
- **Workflows** from `.windsurf/workflows/` — reusable automation for common tasks
- **Skills** from `.windsurf/skills/` — specific capabilities like spec creation and test running

## Your First Workflow

Try creating a new feature spec using Cascade:

1. Open Cascade (the AI panel in Windsurf)
2. Type: "Create a spec for a user notification feature that sends email alerts when tasks are overdue"
3. Cascade will follow the SDD process defined in the rules:
   - Create the spec directory structure
   - Generate requirements in EARS format
   - Present them for your review
   - Generate the technical design
   - Break it into implementable tasks
   - Implement each task using TDD

## Understanding the Project Structure

```
windsurf-sdd-starter/
├── .windsurf/              # Windsurf configuration
│   ├── rules/              # Standards Cascade follows automatically
│   ├── workflows/          # Reusable automation workflows
│   ├── memories/           # Persistent project context
│   └── skills/             # Specific task capabilities
├── specs/                  # SDD specifications
│   ├── _templates/         # Blank templates for new specs
│   └── example-task-tracker-api/  # Completed reference spec
├── src/                    # Application source code
│   ├── api/                # HTTP endpoint definitions
│   ├── models/             # Data models and validation
│   ├── repositories/       # Data access layer
│   └── services/           # Business logic
├── tests/                  # Test suites
│   ├── unit/               # Unit tests (isolated, fast)
│   └── integration/        # Integration tests (API-level)
└── docs/                   # Documentation
```

## Key Concepts

### Rules
Rules are coding standards that Cascade reads and follows on every interaction. They ensure consistent output regardless of who is prompting. See `.windsurf/rules/` for the rules included in this starter kit.

### Workflows
Workflows define multi-step processes that Cascade can execute. They're like runbooks that the AI follows. Invoke them by describing the workflow you want to run, or reference the workflow name. See `.windsurf/workflows/` for available workflows.

### Memories
Memories persist context across Cascade sessions. They capture architecture decisions, project conventions, and other context that would otherwise be lost between conversations. See `.windsurf/memories/`.

### Specs
Specs are the heart of SDD. Each feature gets a spec directory containing requirements, design, tasks, and an implementation log. Specs are the single source of truth that drives all code. See `specs/`.

## Next Steps

- Read [Advanced SDD Practices](02-advanced-sdd.md) for deeper techniques
- Review the [Workflow Reference](03-workflow-reference.md) for all available workflows
- Explore the `specs/example-task-tracker-api/` directory to see a complete spec-to-code example
- Try the TDD cycle workflow on one of the example tasks
