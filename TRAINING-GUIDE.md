# SDD Training & Enablement Guide

A structured training plan for rolling out Spec-Driven Design to your team using the materials in this repository. Designed for groups of any size — from a 5-person pilot to a 50-person organization-wide rollout.

---

## Training Overview

| Session | Audience | Duration | Goal |
|---------|----------|----------|------|
| **101: SDD Fundamentals** | All developers | 1-2 hours | Understand SDD, see it in action, run first workflow |
| **201: Hands-On SDD** | All developers | 2-3 hours | Build a feature end-to-end using SDD + TDD |
| **Office Hours** | All developers | 30 min/week | Ongoing support, iteration, and knowledge sharing |

### Recommended Schedule

- **Day 1**: 101 session
- **Day 3-5**: 201 session (after developers have explored the starter kit)
- **Weekly**: 30-minute office hours for ongoing support

---

## 101 Session — SDD Fundamentals

**Duration:** 1-2 hours  
**Format:** Interactive walkthrough + hands-on exploration  
**Prerequisites:** Windsurf IDE installed, Git configured

### Agenda

#### 1. The Problem (10 min)

Set the stage by discussing common challenges with AI-assisted development:

- **Context loss** — AI forgets everything between sessions
- **Inconsistent output** — Each developer prompts differently and gets different results
- **Tribal knowledge** — Standards exist in wikis nobody reads
- **"Vibe coding"** — Unstructured AI prompting produces unpredictable quality
- **Onboarding friction** — New team members spend weeks learning implicit conventions

**Key message:** *These problems aren't about the AI — they're about the process around the AI.*

#### 2. What is SDD? (10 min)

Walk through the SDD pipeline:

```
Constitution → Specification → Design → Task Breakdown → TDD Implementation → Verification
```

Key concepts to cover:
- **Constitution** — Governing principles that constrain all decisions
- **Specs as source of truth** — Define WHAT and WHY before HOW
- **Clarification before planning** — Validate specs to reduce rework
- **TDD as proof** — Tests provide machine-verifiable evidence that the system works
- **Technology independence** — SDD works with any stack

#### 3. Walk Through Rules & Memories (15 min)

Open the starter kit in Windsurf and show:

- **`.windsurf/rules/`** — Explain what rules are and how Cascade uses them automatically
  - `code-standards.md` — Naming, organization, documentation
  - `testing-standards.md` — TDD workflow, test structure, coverage
  - `security-standards.md` — Auth, secrets, input validation
  - `sdd-process.md` — The full SDD methodology as a rule
- **`.windsurf/memories/`** — Explain persistent context
  - `project-context.md` — What the project is
  - `architecture-decisions.md` — ADRs that persist across sessions

**Key message:** *Rules are not documentation — they're instructions the AI follows automatically. Standards are enforced at code generation time, not after.*

#### 4. Show the Completed Example (15 min)

Walk through `specs/example-task-tracker-api/`:

- **`requirements.md`** — Show EARS format, acceptance criteria
- **`design.md`** — Show data models, API contracts, traceability matrix
- **`tasks.md`** — Show task decomposition with dependencies
- **`implementation-log.md`** — Show progress tracking

Then show the corresponding code in `src/` and tests in `tests/`:
- Point out how every test traces back to a requirement
- Run `pytest` to show 77 tests passing

**Key message:** *This is what "done" looks like in SDD — full traceability from requirements to tests to code.*

#### 5. Run Tests (5 min)

Have everyone run:

```bash
cd windsurf/
python3 -m venv .venv   # needs python3-venv on Debian/Ubuntu; on Windows: python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

Verify 77 tests pass. This confirms the reference implementation is correctly set up.

#### 6. Try a Simple Prompt (15 min)

Have developers open Cascade and try a simple prompt:

```
Add a "description" field to the Task model. It should be an optional string, max 500 characters.
```

Observe how:
- Cascade follows the coding standards from rules
- Tests are written first (testing standards rule)
- Input validation is included (security standards rule)
- The code matches the existing patterns (memories provide context)

**Key message:** *Without rules, every developer gets different output. With rules, everyone gets consistent, standards-compliant code.*

#### 7. Q&A (10-15 min)

Common questions to prepare for:
- "Does this slow us down?" — Initial investment, but fewer bugs and faster iterations
- "What about legacy code?" — There's a workflow for that (covered in 201)
- "How does this work with our CI/CD?" — Rules + tests integrate naturally
- "What if the AI ignores the rules?" — Rules are loaded automatically; show how to verify

---

## 201 Session — Hands-On SDD

**Duration:** 2-3 hours  
**Format:** Live coding workshop  
**Prerequisites:** Completed 101 session, starter kit cloned and working

### Agenda

#### 1. Create a New Feature Spec (30 min)

Live demo: Create a spec from scratch using the `spec-to-code` workflow.

```
Create a spec for a user notification feature that sends email alerts when tasks are overdue.
```

Walk through each step:
1. **Spec Init** — Cascade creates the spec directory from templates
2. **Requirements** — Show EARS format being applied automatically
3. **Review** — Pause, review requirements together, ask for clarifications
4. **Design** — Cascade generates design with traceability
5. **Tasks** — Cascade breaks design into ordered, testable tasks

**Key message:** *The spec is reviewed and approved BEFORE any code is written. This is the most important part of SDD.*

#### 2. EARS Requirements Format (15 min)

Explain the requirement types with examples:

| Type | Pattern | Example |
|------|---------|---------|
| **Ubiquitous** | The system shall... | The system shall validate all input at API boundaries |
| **Event-driven** | When [event], the system shall... | When a task becomes overdue, the system shall send a notification |
| **State-driven** | While [state], the system shall... | While a user is logged in, the system shall display their tasks |
| **Unwanted behavior** | If [condition], the system shall... | If authentication fails 3 times, the system shall lock the account |
| **Optional** | Where [feature], the system shall... | Where email notifications are enabled, the system shall send daily digests |

#### 3. Live TDD Cycle (30 min)

Pick one task from the spec and demonstrate the red-green-refactor cycle:

1. **Red** — Write a failing test based on the task's acceptance criteria
2. **Green** — Implement the minimum code to make the test pass
3. **Refactor** — Clean up while keeping tests green
4. **Log** — Update the implementation log

Use the `tdd-cycle` workflow to drive this.

**Key message:** *Tests are written FIRST. The code exists to make the tests pass, not the other way around. This is how you prove correctness.*

#### 4. Legacy Modernization Workflow (20 min)

Demo the `legacy-modernize` workflow:

1. **Context capture** — Cascade scans existing code and generates a context document
2. **Gap analysis** — What to preserve, improve, or remove
3. **Modern spec** — Write a new SDD spec based on captured context
4. **Build and validate** — Implement with TDD, using legacy behavior as the test oracle

**Key message:** *Don't try to incrementally update legacy systems. Capture the context, then start fresh on solid foundations.*

#### 5. Context Document Generation (15 min)

Demo the `context-doc` workflow:

- Point Cascade at any existing codebase
- Generate a comprehensive context document
- Show how this document becomes a memory for future sessions

**Key message:** *Memories reduce prompt load. Instead of re-explaining your codebase every session, the context is pre-loaded automatically.*

#### 6. Customizing for Your Team (20 min)

Show how to:
- **Add team-specific rules** — Create new `.md` files in `.windsurf/rules/`
- **Create custom workflows** — Add `.md` files in `.windsurf/workflows/`
- **Update memories** — Add architecture decisions as they're made
- **Modify spec templates** — Adapt EARS templates for your domain

Live exercise: Have teams draft one custom rule for their specific needs.

#### 7. Q&A + Next Steps (15 min)

Discuss:
- What specs will each team create this week?
- Which repositories to pilot SDD in?
- When to schedule the first office hours session?

---

## Office Hours — Ongoing Support

**Duration:** 30 minutes/week  
**Format:** Open discussion + screen sharing  
**Cadence:** Weekly for the first month, then bi-weekly

### Typical Agenda

1. **Wins & Patterns** (5 min) — What worked well this week?
2. **Spec Reviews** (10 min) — Review specs teams have created, provide feedback
3. **Rule/Workflow Iteration** (10 min) — Help teams customize rules and workflows
4. **Issues & Blockers** (5 min) — Address problems encountered during the week

### Topics to Cover Over Time

| Week | Focus |
|------|-------|
| **1** | Review first specs, address initial confusion, reinforce TDD discipline |
| **2** | Customize rules for team standards, discuss EARS format questions |
| **3** | Review implementation PRs, discuss traceability, refine workflows |
| **4** | Metrics review (test coverage, spec completion), plan expansion |
| **5+** | Advanced topics: CI/CD integration, cross-team sharing, legacy modernization |

---

## Enablement Materials Mapping

### Which Materials for Which Session

| Material | 101 | 201 | Office Hours |
|----------|-----|-----|-------------|
| **Windsurf rules** (`.windsurf/rules/`) | Walkthrough | Customize | Iterate |
| **Windsurf workflows** (`.windsurf/workflows/`) | Overview | Live demo | Refine |
| **Windsurf memories** (`.windsurf/memories/`) | Explain | Add new ones | Update |
| **Spec templates** (`specs/_templates/`) | Show | Use | Adapt |
| **Reference spec** (`specs/example-task-tracker-api/`) | Walkthrough | Reference | — |
| **Reference implementation** (`src/` + `tests/`) | Run tests | TDD demo | — |
| **Devin Getting Started** (`devin/GETTING-STARTED.md`) | — | Optional | Reference |
| **Devin Playbooks** (`devin/playbooks/`) | — | Optional | Reference |

### For Teams Using Devin

If your team uses Devin (in addition to or instead of Windsurf), add these to the training:

| Session | Additional Content |
|---------|-------------------|
| **101** | Walk through [Devin Getting Started](./devin/GETTING-STARTED.md) and the two approaches (Conversational vs Playbook) |
| **201** | Set up Devin Knowledge and Playbooks, run a spec session with Devin |
| **Office Hours** | Refine playbooks, review Devin-generated PRs |

---

## Key Talking Points

Use these throughout training to reinforce the SDD mindset:

- **"Rules, not tribal knowledge"** — Standards are enforced at code generation time, not after the fact in code review
- **"Tests are the proof"** — For skeptics, TDD provides machine-verifiable evidence that the system works correctly
- **"Clone and go"** — New team members get the full team context by cloning one repo and opening it in Windsurf
- **"Start fresh with context"** — For legacy modernization, capture everything first, then rebuild on solid foundations
- **"Memories reduce prompt load"** — Persistent context means less typing and more consistent results every session
- **"Specs prevent vibe coding"** — The structured pipeline eliminates unstructured, unpredictable AI prompting

---

## Measuring Success

Track these metrics to measure SDD adoption and impact:

### Process Metrics
- Number of features following full SDD pipeline
- Time from spec to production
- Number of spec/plan iterations before approval

### Quality Metrics
- Bug rate in SDD vs non-SDD features
- Test coverage for SDD features
- Number of integration issues

### Team Metrics
- Developer satisfaction with AI-assisted development
- Onboarding time for new team members
- Cross-team consistency of code output

### Review Cadence
- **Week 2**: First checkpoint — are teams creating specs?
- **Week 4**: Second checkpoint — are teams following TDD?
- **Week 8**: Full review — metrics, feedback, expansion plan

---

## Rollout Checklist

### Before Training
- [ ] Clone this repository
- [ ] Verify starter kit works (`pytest` passes)
- [ ] Ensure all attendees have Windsurf installed
- [ ] Prepare a sample feature idea relevant to your team's domain
- [ ] Schedule 101, 201, and first office hours sessions

### After 101
- [ ] All attendees have cloned the starter kit
- [ ] All attendees can run tests successfully
- [ ] All attendees have tried a simple prompt with rules active

### After 201
- [ ] Each team has identified 1-2 features for SDD pilot
- [ ] Each team has drafted at least one custom rule
- [ ] Office hours cadence is established

### After Week 4
- [ ] At least 2 features have completed the full SDD pipeline
- [ ] Team-specific rules and workflows are committed to Git
- [ ] Metrics tracking is in place
- [ ] Expansion plan is defined
