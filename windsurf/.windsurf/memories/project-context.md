# Project Context

## What This Repository Is

This is a Windsurf SDD Starter Kit — a ready-to-use project template that implements Spec-Driven Development (SDD) and Test-Driven Development (TDD) workflows using Windsurf's Cascade AI.

## How It's Organized

- `.windsurf/rules/` — Team coding standards that Cascade follows automatically
- `.windsurf/workflows/` — Reusable automation workflows invokable via slash commands
- `.windsurf/memories/` — Persistent project context (this file and others)
- `.windsurf/skills/` — Reusable skills for common tasks
- `specs/` — Spec-Driven Development specs (templates and examples)
- `src/` — Application source code
- `tests/` — Test suites (unit, integration, e2e)
- `docs/` — Documentation and guides

## Development Philosophy

1. **Spec First**: Every feature starts with a spec before any code is written
2. **Test First**: Every implementation follows TDD (red-green-refactor)
3. **Rules Enforce Standards**: Coding standards are encoded as rules, not tribal knowledge
4. **Workflows Automate Process**: Repeatable processes are workflows, not memory
5. **Context is Shared**: Memories and rules travel with the repo — every team member gets the same Cascade experience

## Key Workflows

- `/spec-to-code` — Full SDD pipeline from idea to tested code
- `/tdd-cycle` — Red-green-refactor for a single task
- `/legacy-modernize` — Context-capture and rebuild for legacy systems
- `/pr-review` — Structured code review against team standards
- `/context-doc` — Generate context documents for existing codebases
- `/wiki-gen` — Auto-generate project wiki from code and specs
