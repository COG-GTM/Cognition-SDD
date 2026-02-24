# Getting Started with Spec-Driven Development (SDD) and Devin

Welcome! This guide will help you implement Spec-Driven Development (SDD) with Devin in your organization.

## What's in This Package?

- **IMPLEMENTATION-SUMMARY.md** - Executive overview (10-15 min read)
- **spec-driven-development-standalone.md** - Complete implementation guide (1-2 hour read)
- **README.md** - Quick reference and setup instructions
- **playbooks/** - Four ready-to-use Devin playbooks (.devin.md files)
- **example-*.json/.md** - Configuration templates for Knowledge, DeepWiki, and PR templates
- **AGENTS-devin-section.md** - Optional section to add to spec-kit's AGENTS.md

## Who Should Read What?

### 📊 Engineering Leaders / Decision-Makers (10-15 minutes)

**Read:**
1. **IMPLEMENTATION-SUMMARY.md** - Start here for the "why" and high-level approach

**Focus on these sections:**
- Executive Summary
- Two Approaches to SDD with Devin (Conversational vs Playbook-Based)
- Optional: Windsurf + Devin Split Workflow
- Implementation Paths

**Key takeaway:** Understand the ROI, two rollout approaches, and recommended timeline.

---

### 🏗️ Tech Leads / SDD Champions (30-45 minutes)

**Read in this order:**
1. **IMPLEMENTATION-SUMMARY.md** - Get the overview
2. **README.md** - Focus on the "Quick Start" section
3. **spec-driven-development-standalone.md** - Read these sections:
   - Quick Start: Two Approaches to SDD with Devin
   - Layer 1: Organizational Policy
   - Layer 2: Repository Structure & Tooling
   - Layer 3: Devin Configuration
   - Optional: Working with Windsurf for Spec/Plan Authoring

**Key takeaway:** Understand how to set up SDD in your organization and which approach to start with.

---

### 👨‍💻 Hands-On Implementers (1-2 hours, hands-on)

**Read:**
1. **README.md** - Focus on "Quick Start" section
2. **spec-driven-development-standalone.md** - Read the "Quick Start: Two Approaches" section

**Then do:**
1. Follow the Conversational approach for your first feature
2. Once comfortable, import the four playbooks from `playbooks/` directory
3. Switch to Playbook-Based approach for ongoing work

**Key takeaway:** Learn by doing - run one complete SDD cycle (spec → plan → tasks → implementation).

---

## Recommended Rollout Path

### Week 1-2: Pilot with Conversational Approach

**Goal:** Validate SDD with minimal setup

**Steps:**
1. Pick one pilot repository
2. (Optional) Run `specify init . --here --force --ai windsurf` to add `.specify/` structure
3. Commit the generated files to Git
4. For one feature, give Devin these instructions:

   **Step 1 - Create Spec:**
   ```
   Before touching code, create a spec file at .specify/specs/<feature-id>-<name>/spec.md.
   
   The spec must include:
   - Problem statement
   - User stories / scenarios
   - In-scope / out-of-scope
   - Acceptance criteria
   
   Do not implement until I've reviewed this spec.
   ```

   **Step 2 - Create Plan:**
   ```
   Create a technical implementation plan at .specify/specs/<feature-id>-<name>/plan.md.
   
   The plan should cover:
   - Architecture / key components
   - Changes by module/file
   - Data model changes
   - Testing strategy
   ```

   **Step 3 - Create Tasks:**
   ```
   Create a task list at .specify/specs/<feature-id>-<name>/tasks.md.
   
   Use checkboxes, one task per change:
   - [ ] Task 1
   - [ ] Task 2
   ```

   **Step 4 - Implement:**
   ```
   Work through .specify/specs/<feature-id>-<name>/tasks.md in order.
   
   For each task:
   1. Make code changes
   2. Add/update tests
   3. Mark as [x] when done
   
   Open a PR linking spec, plan, and tasks.
   ```

5. Review the spec, plan, and implementation
6. Gather feedback from the team

**Success criteria:** Team completes 1-2 features using the Conversational approach and likes the workflow.

---

### Week 3-4: Scale with Playbook-Based Approach

**Goal:** Formalize SDD with Devin-native features

**Steps:**

1. **Create Devin Playbooks** (15 minutes)
   - Go to Devin Settings > Playbooks
   - Create 4 new playbooks using the content from:
     - `playbooks/sdd_create_spec.devin.md`
     - `playbooks/sdd_create_plan.devin.md`
     - `playbooks/sdd_create_tasks.devin.md`
     - `playbooks/sdd_implement_tasks.devin.md`
   - Share with your organization

2. **Create Knowledge Items** (10 minutes)
   - Go to Devin Settings > Knowledge
   - Create a new Knowledge item using `example-knowledge.json` as a template
   - Customize for your organization's specific practices
   - Pin to all repos (or specific repos for pilot)

3. **Add DeepWiki Configuration** (5 minutes per repo)
   - Copy `example-wiki-json.json` to `.devin/wiki.json` in each repo
   - Customize the pages array for your repo structure
   - Commit to Git

4. **Update PR Template** (5 minutes)
   - Copy `example-pr-template.md` to `.github/pull_request_template.md`
   - Customize for your workflow
   - Commit to Git

5. **Run First Playbook-Based Feature**
   - Start Devin session
   - Attach "SDD: Create Feature Specification" playbook
   - After spec approval, new session with "SDD: Create Implementation Plan" playbook
   - After plan approval, new session with "SDD: Generate Task List" playbook
   - After tasks approval, new session with "SDD: Implement Tasks" playbook

**Success criteria:** Team completes 2-3 features using playbooks and sees improved consistency.

---

### Week 5+: Expand and Optimize

**Goal:** Roll out to more teams and repos

**Steps:**
1. Expand to 3-5 additional repositories
2. Train additional teams on SDD workflow
3. (Optional) Add Windsurf for spec/plan authoring
4. Track metrics:
   - Time from spec to production
   - Bug rates in SDD vs non-SDD features
   - Team satisfaction
5. Refine playbooks and Knowledge based on feedback
6. Share success stories internally

---

## Two Approaches Compared

### Approach 1: Conversational (Quick Start)

**Best for:** First experiments, demos, small teams

**How it works:** Give Devin plain instructions for each phase

**Pros:**
- ✅ Low ceremony, easy to understand
- ✅ No setup required
- ✅ Great for "try before you buy"

**Cons:**
- ❌ Every engineer must remember the flow
- ❌ No machine-enforced phase boundaries
- ❌ Easy to slip back to "vibe coding"

---

### Approach 2: Playbook-Based (Production Scale)

**Best for:** Organization-wide rollout, multiple teams

**How it works:** Set up Knowledge, Playbooks, and DeepWiki once, then use for all SDD work

**Pros:**
- ✅ Consistent behavior across all engineers
- ✅ Forbidden Actions prevent phase violations
- ✅ Knowledge auto-recalls SDD policies
- ✅ Update process once, applies everywhere

**Cons:**
- ❌ 30-60 minute setup time
- ❌ Requires understanding Devin's features

---

## Optional: Windsurf + Devin Split Workflow

If your engineers use Windsurf, you can split the workflow:

**Windsurf (Inner Loop):** Spec/plan authoring in the IDE
- Uses native `/speckit.specify` and `/speckit.plan` commands
- Interactive refinement with human collaboration
- Commits specs/plans to Git

**Devin (Outer Loop):** Implementation and delivery
- Reads committed specs/plans from Git
- Uses playbooks to implement systematically
- Manages PRs and keeps code in sync

**Setup:**
1. Install Windsurf locally: https://windsurf.com/
2. Run `specify init . --here --force --ai windsurf` in your repo
3. Commit `.windsurf/` and `.specify/` to Git
4. Engineers use Windsurf for spec/plan, Devin for implementation

**Benefits:**
- Leverage native tooling (Windsurf's slash commands)
- Human-AI collaboration for specs/plans
- Autonomous execution for implementation
- Clear handoff via Git

**When to use:** Teams comfortable with multiple tools, specs require significant human input

**When to skip:** Prefer single-tool simplicity, specs can be created from ticket descriptions

---

## Common Questions

### Q: Do we need to install the spec-kit CLI?

**A:** Optional. It's useful for bootstrapping the `.specify/` directory structure, but you can also set it up manually. The CLI is not needed for day-to-day SDD work with Devin.

### Q: Do we need Windsurf?

**A:** No, Devin can handle the entire SDD workflow independently. Windsurf is optional for teams that want to split spec/plan authoring (Windsurf) from implementation (Devin).

### Q: Which approach should we start with?

**A:** Start with Conversational (weeks 1-2) to validate that SDD works for your team, then graduate to Playbooks (week 3+) for production scale and better enforcement.

### Q: What if we already have some specification practices?

**A:** Perfect! See the "Organizations with Partial SDD (Migration)" sections in the main guide. You can wrap existing artifacts (protocol docs, OpenAPI specs, codegen scripts) into the SDD structure without rewriting everything.

### Q: How do we choose between ticket-based and feature-based naming?

**A:** Either works:
- **Ticket-based:** `.specify/specs/JIRA-123-feature-name/spec.md`
- **Feature-based:** `.specify/specs/001-feature-name/spec.md`

Pick one convention and be consistent across your organization.

### Q: What's the difference between `.specify/` and `specs/`?

**A:** The spec-kit CLI generates a `.specify/` directory (with dot prefix) containing `memory/`, `templates/`, `scripts/`, and `specs/`. This is the recommended structure. Some older documentation shows root-level `specs/` - we recommend using `.specify/specs/` for consistency with spec-kit.

### Q: Can we use this with our existing CI/CD?

**A:** Yes! Add checks to your CI pipeline that fail if:
- Implementation PRs lack links to spec/plan/tasks files
- Tests don't exist for new features
- Constitutional principles are violated

See `example-pr-template.md` for a template that enforces these checks.

---

## Next Steps

1. **Right now:** Read the appropriate sections based on your role (see "Who Should Read What" above)
2. **This week:** Pick a pilot repo and run the Conversational approach for one feature
3. **Next week:** Gather feedback and decide whether to continue
4. **Week 3-4:** Set up playbooks and Knowledge if the team likes SDD
5. **Week 5+:** Expand to more repos and teams

---

## Need Help?

- **Full documentation:** See `spec-driven-development-standalone.md`
- **Quick reference:** See `README.md`
- **Executive summary:** See `IMPLEMENTATION-SUMMARY.md`
- **Playbooks:** See `playbooks/` directory
- **Examples:** See `example-*.json` and `example-*.md` files

For questions or support, contact your Cognition customer success team.

---

**Version:** 2.0 - November 2025  
**Based on:** GitHub spec-kit + Devin workflows  
**License:** For Cognition AI customers
