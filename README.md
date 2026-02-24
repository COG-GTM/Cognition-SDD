# Cognition Spec-Driven Design (SDD)

Spec-Driven Design (SDD) is a methodology where every feature starts with a structured specification before any code is written. By defining requirements, architecture, and task breakdowns upfront, AI coding agents produce higher-quality, more consistent results — and human reviewers can verify intent before reviewing implementation.

This repository contains production-ready SDD implementation packages for **two Cognition tools**: Devin and Windsurf. Use one or both depending on your team's workflow.

---

## 📂 Repository Structure

```
Cognition-SDD/
├── devin/       # SDD implementation package for Devin
├── windsurf/    # SDD starter kit for Windsurf
└── README.md    # This file
```

---

## Devin — SDD Implementation Package

**[→ Go to Devin SDD Materials](./devin/)**

Everything you need to implement Spec-Driven Development with Devin, including:

- **Comprehensive Guide** — Full implementation guide covering the four-layer operating model, repository structure, and day-to-day workflows
- **4 Ready-to-Use Playbooks** — One for each SDD phase: Create Spec → Create Plan → Generate Tasks → Implement Tasks
- **Integration Templates** — AGENTS.md section, Knowledge items, DeepWiki config, and PR templates
- **Two Approaches** — Start with conversational prompting (quick start), then graduate to playbook-based automation (production scale)

### Quick Start with Devin

1. Review the [Getting Started guide](./devin/GETTING-STARTED.md)
2. Set up [Devin Knowledge](./devin/example-knowledge.json) and [Playbooks](./devin/playbooks/)
3. Run your first SDD cycle

---

## Windsurf — SDD Starter Kit

**[→ Go to Windsurf SDD Materials](./windsurf/)**

A complete, clone-and-go starter kit for Spec-Driven Development with Windsurf, including:

- **Windsurf Rules** — Coding standards, testing standards, security standards, and SDD process rules that Cascade follows automatically
- **Workflows** — Repeatable processes: spec-to-code pipeline, TDD cycles, legacy modernization, PR reviews, and more
- **Spec Templates** — Blank templates for requirements (EARS format), design, tasks, and implementation logs
- **Reference Implementation** — A fully built Task Tracker API with 49 tests and 95%+ coverage, showing the complete SDD pipeline in action
- **Documentation** — Getting started, advanced techniques, and workflow reference guides

### Quick Start with Windsurf

1. Clone or copy the `windsurf/` directory into your project
2. Open in Windsurf — Cascade auto-loads all rules, memories, and workflows
3. Follow the [Getting Started guide](./windsurf/docs/01-getting-started.md)

---

## Comparison

| | **Devin** | **Windsurf** |
|---|---|---|
| **Best For** | Autonomous implementation & delivery | IDE-based spec authoring & development |
| **How It Works** | Playbooks + Knowledge drive Devin sessions | Rules + Workflows guide Cascade in the IDE |
| **Spec Creation** | Conversational or playbook-driven | Workflow-driven with templates |
| **Implementation** | Devin implements autonomously via PRs | Developer + Cascade implement via TDD in IDE |
| **Team Scaling** | Organization-wide playbooks & Knowledge | Git-committed rules & workflows travel with the repo |
| **Testing** | Spec-defined acceptance criteria | Full TDD with red-green-refactor cycles |

## Using Both Together

Devin and Windsurf complement each other in a split workflow:

- **Windsurf** for spec and plan authoring in the IDE (interactive, iterative)
- **Devin** for implementation and delivery (autonomous, PR-based)
- **Handoff** via Git commits — specs authored in Windsurf are picked up by Devin playbooks

See the [Devin guide's Windsurf integration section](./devin/spec-driven-development-standalone.md) for detailed setup.

---

## Getting Help

- **Devin**: Review the [Implementation Summary](./devin/IMPLEMENTATION-SUMMARY.md) and troubleshooting section in the main guide
- **Windsurf**: See the [documentation](./windsurf/docs/) for setup, advanced practices, and workflow reference
- **spec-kit**: Both packages build on the [spec-kit methodology](https://github.com/github/spec-kit)

---

## License

MIT
