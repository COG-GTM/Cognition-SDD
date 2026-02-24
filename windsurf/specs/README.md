# Specs Directory

This directory contains all Spec-Driven Development (SDD) specifications for the project.

## Structure

```
specs/
├── _templates/           # Reusable spec templates
│   ├── requirements.md   # Requirements template (EARS format)
│   ├── design.md         # Technical design template
│   ├── tasks.md          # Task breakdown template
│   └── implementation-log.md  # Progress tracking template
└── example-task-tracker-api/  # Completed reference spec
    ├── requirements.md
    ├── design.md
    ├── tasks.md
    └── implementation-log.md
```

## Creating a New Spec

1. Create a new directory: `specs/[feature-name]/`
2. Copy templates from `specs/_templates/` into your new directory
3. Fill in the requirements first, get them reviewed and approved
4. Create the design based on approved requirements
5. Break the design into tasks
6. Implement using TDD (red-green-refactor for each task)
7. Log progress in the implementation log

Or use the Windsurf workflow: `/spec-to-code [feature description]`

## The SDD Pipeline

```
Requirements → Design → Tasks → Tests → Implementation → Verification
```

Each phase must be reviewed and approved before moving to the next. This ensures that code is always driven by a clear, traceable specification.
