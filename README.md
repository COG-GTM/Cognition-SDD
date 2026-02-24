# Cognition Spec-Driven Design (SDD)

Production-ready implementation materials for adopting **Spec-Driven Design** with [Windsurf](https://windsurf.com) and [Devin](https://devin.ai). Clone this repo, pick your tool, and start building software the right way — specs first, tests first, code last.

---

## What is Spec-Driven Design?

Spec-Driven Design flips the traditional relationship between specifications and code. Instead of specs being scaffolding you discard once the "real work" of coding begins, **specifications become the single source of truth** that directly drives implementation.

Every feature follows a structured pipeline before a single line of code is written:

```mermaid
graph LR
    A["1. Constitution"] --> B["2. Specification"]
    B --> C["3. Design"]
    C --> D["4. Task Breakdown"]
    D --> E["5. TDD Implementation"]
    E --> F["6. Verification"]

    style A fill:#1a1a2e,stroke:#e94560,color:#fff
    style B fill:#1a1a2e,stroke:#e94560,color:#fff
    style C fill:#1a1a2e,stroke:#e94560,color:#fff
    style D fill:#1a1a2e,stroke:#e94560,color:#fff
    style E fill:#1a1a2e,stroke:#e94560,color:#fff
    style F fill:#1a1a2e,stroke:#e94560,color:#fff
```

| Phase | What Happens | Output |
|-------|-------------|--------|
| **Constitution** | Establish governing principles for your project — code quality, security, testing, architecture constraints | `constitution.md` |
| **Specification** | Define WHAT to build and WHY. No technology choices yet. User stories, scenarios, acceptance criteria | `spec.md` |
| **Design** | Define HOW — architecture, data models, API contracts, traceability back to requirements | `design.md` |
| **Task Breakdown** | Decompose design into small, ordered, testable tasks with dependencies | `tasks.md` |
| **TDD Implementation** | For each task: write failing test → implement → refactor → verify | Production code + tests |
| **Verification** | All tests pass, coverage met, implementation matches spec, requirements traceable to tests | Ship it |

### Why This Matters

SDD ensures that AI coding agents — and the humans reviewing their output — are always working from a shared, structured understanding of what needs to be built. The result: fewer bugs, faster iteration, and consistent quality across the entire team.

---

## Repository Structure

```
Cognition-SDD/
├── devin/              # SDD implementation package for Devin
├── windsurf/           # SDD starter kit for Windsurf (clone-and-go)
├── TRAINING-GUIDE.md   # Training plan for rolling out SDD to your team
└── README.md           # This file
```

---

## Windsurf — SDD Starter Kit

**[→ Go to Windsurf SDD Materials](./windsurf/)**

A complete, **clone-and-go** starter kit for Spec-Driven Design with Windsurf. Drop it into any project and your entire team gets the same AI-assisted experience from day one.

### What's Inside

| Component | What It Does |
|-----------|-------------|
| **Rules** (`.windsurf/rules/`) | Coding standards, testing standards, security standards, SDD process — Cascade follows these automatically on every interaction |
| **Workflows** (`.windsurf/workflows/`) | Repeatable automation: spec-to-code pipeline, TDD cycles, legacy modernization, PR reviews, context docs, wiki generation |
| **Memories** (`.windsurf/memories/`) | Persistent project context and architecture decisions that survive across sessions |
| **Skills** (`.windsurf/skills/`) | Spec creation, test running, spec validation capabilities |
| **Spec Templates** (`specs/_templates/`) | EARS-format requirements, design, tasks, and implementation log templates |
| **Reference Implementation** (`src/` + `tests/`) | Fully built Task Tracker API — 77 tests, 98%+ coverage, complete traceability |
| **Documentation** (`docs/`) | Getting started, advanced techniques, workflow reference |

### Quick Start

```bash
# Clone or copy the windsurf/ directory into your project
# Open in Windsurf — Cascade auto-loads all rules, memories, and workflows
# Follow the Getting Started guide
```

1. Clone or copy `windsurf/` into your project
2. Open in Windsurf — Cascade auto-loads all context
3. Follow the [Getting Started guide](./windsurf/docs/01-getting-started.md)

---

## Devin — SDD Implementation Package

**[→ Go to Devin SDD Materials](./devin/)**

Everything you need to implement Spec-Driven Design with Devin at scale, including playbooks, guides, and integration templates.

### What's Inside

| Component | What It Does |
|-----------|-------------|
| **Comprehensive Guide** | Full implementation guide covering the four-layer operating model, repository structure, and workflows |
| **4 Playbooks** (`playbooks/`) | One for each SDD phase: Create Spec → Create Plan → Generate Tasks → Implement Tasks |
| **Integration Templates** | Knowledge items, DeepWiki config, AGENTS.md section, PR templates |
| **Two Approaches** | Start with conversational prompting (quick start), then graduate to playbook-based automation (production scale) |

### Quick Start

1. Review the [Getting Started guide](./devin/GETTING-STARTED.md)
2. Set up [Devin Knowledge](./devin/example-knowledge.json) and [Playbooks](./devin/playbooks/)
3. Run your first SDD cycle

---

## Comparison

| | **Windsurf** | **Devin** |
|---|---|---|
| **Best For** | IDE-based spec authoring & development | Autonomous implementation & delivery |
| **How It Works** | Rules + Workflows guide Cascade in the IDE | Playbooks + Knowledge drive Devin sessions |
| **Spec Creation** | Workflow-driven with templates | Conversational or playbook-driven |
| **Implementation** | Developer + Cascade implement via TDD in IDE | Devin implements autonomously via PRs |
| **Team Scaling** | Git-committed rules & workflows travel with the repo | Organization-wide playbooks & Knowledge |
| **Testing** | Full TDD with red-green-refactor cycles | Spec-defined acceptance criteria |

### Using Both Together

Windsurf and Devin complement each other in a split workflow:

- **Windsurf (Inner Loop)** — Spec and plan authoring in the IDE. Interactive, iterative, human-AI collaboration.
- **Devin (Outer Loop)** — Implementation and delivery. Autonomous, PR-based, scalable.
- **Handoff** — Via Git commits. Specs authored in Windsurf are picked up by Devin playbooks.

See the [Devin guide's Windsurf integration section](./devin/spec-driven-development-standalone.md) for detailed setup.

---

## Common Pain Points SDD Solves

| Pain Point | How SDD Addresses It |
|-----------|---------------------|
| **Inconsistent AI output across developers** | Rules enforce the same standards for every developer, every time |
| **Context loss between sessions** | Memories persist architecture decisions and project context across conversations |
| **Legacy modernization is painful** | Context-capture workflow documents everything, then you rebuild on solid foundations |
| **Context window limitations** | Rules and memories reduce prompt size by pre-loading key context automatically |
| **Cultural resistance / skeptics** | TDD provides machine-verifiable proof — tests are the evidence, not subjective claims |
| **Onboarding takes too long** | Clone repo → open in Windsurf → all context loads automatically. Day-one productivity. |
| **Tribal knowledge silos** | Standards are encoded as rules the AI follows, not buried in wikis nobody reads |
| **"Vibe coding" with AI** | Structured spec → requirements → design → tasks pipeline eliminates unstructured AI prompting |

---

## Training & Enablement

**[→ See the full Training Guide](./TRAINING-GUIDE.md)**

This repo includes a structured training plan for rolling out SDD to your team:

| Session | Duration | Focus |
|---------|----------|-------|
| **101: SDD Fundamentals** | 1-2 hours | What SDD is, rules/memories/workflows, reference implementation walkthrough |
| **201: Hands-On SDD** | 2-3 hours | Create specs from scratch, live TDD cycle, legacy modernization, customization |
| **Office Hours** | 30 min/week | Review team specs, customize rules/workflows, iterate on process |

---

## Community & Ecosystem

SDD is a growing methodology with an active community:

- **[spec-workflow-mcp](https://github.com/Pimzino/spec-workflow-mcp)** — MCP server with dashboard for tracking spec progress (3,800+ stars)
- **[cc-sdd](https://github.com/gotalab/cc-sdd)** — SDD methodology for multiple AI agents (2,600+ stars)
- **[Agent OS](https://buildermethods.com/agent-os)** — Standards management framework for AI-assisted development

---

## Core Principles

These principles are borrowed from the broader SDD community and underpin everything in this repo:

- **Constitution first** — Establish governing principles before any spec work. These constrain all downstream decisions.
- **Clarify before planning** — Validate and refine specs before generating plans. Reduces expensive rework.
- **Technology independence** — SDD works across any tech stack, framework, or language. The methodology is the constant.
- **Enterprise-ready** — Compliance, security, and organizational constraints are first-class concerns, not afterthoughts.
- **Iterative refinement** — Specs are living documents. Update them when requirements change; regenerate plans and tasks.
- **Tests as proof** — TDD provides machine-verifiable evidence that the system works. No subjective claims.

---

## Getting Help

- **Windsurf**: See the [documentation](./windsurf/docs/) for setup, advanced practices, and workflow reference
- **Devin**: Review the [Implementation Summary](./devin/IMPLEMENTATION-SUMMARY.md) and troubleshooting section in the main guide
- **Training**: Follow the [Training Guide](./TRAINING-GUIDE.md) for structured team enablement
- **Support**: Contact your Cognition customer success team

---

## License

MIT
