# Spec-Driven Development with Devin - Implementation Summary

## Executive Summary

This package provides a complete implementation guide for adopting Spec-Driven Development (SDD) methodology with Devin. It's designed for both organizations starting fresh (like your organization) and those migrating from partial SDD practices (like your organization).

## What is Spec-Driven Development?

SDD inverts the traditional relationship between specifications and code. Instead of specifications serving as guides, they become executable artifacts that generate implementation. With Devin, this methodology enables:

- **Fewer integration bugs** through explicit specifications and contracts
- **Consistent architecture** enforced by constitutional principles  
- **Faster iteration** by separating WHAT from HOW
- **Better alignment** between product intent and implementation
- **Reusable knowledge** captured in versioned specifications



## Two Approaches to SDD with Devin

### Approach 1: Conversational (Quick Start)
**Best for:** First experiments, demos, small teams, proof-of-concept

Give Devin plain instructions for each phase without setting up playbooks. For each feature:
- Step 0: Create constitution (once per repo)
- Step 1: Create spec at `.specify/specs/<feature-id>/spec.md`
- Step 2: Create plan at `.specify/specs/<feature-id>/plan.md`
- Step 3: Create tasks at `.specify/specs/<feature-id>/tasks.md`
- Step 4: Implement against tasks

**Pros:** Low ceremony, easy to understand, great for "try before you buy"
**Cons:** No enforcement, easy to slip back to vibe coding

### Approach 2: Playbook-Based (Production Scale)
**Best for:** Organization-wide rollout, multiple teams, long-term adoption

Set up Devin-specific features (Knowledge, Playbooks, DeepWiki) once, then use for all SDD work.

**Pros:** Consistent behavior, enforced phase boundaries, scalable
**Cons:** 30-60 minute setup

### Recommended Path
- **Week 1-2:** Use Approach 1 for first 2-3 features to validate SDD
- **Week 3-4:** Set up Approach 2 once the team likes it
- **Week 5+:** Playbooks become the default

## Optional: Windsurf + Devin Split Workflow

Since spec-kit natively supports Windsurf and Cognition owns both tools:

**Windsurf (Inner Loop):** Engineers use Windsurf locally for spec/plan authoring with native `/speckit.*` commands
**Devin (Outer Loop):** Devin implements against committed specs/plans using playbooks
**Handoff:** Via Git commits

**Benefits:**
- Leverage native tooling (Windsurf's slash commands)
- Human-AI collaboration for specs/plans
- Autonomous execution for implementation
- Clear handoff via Git


## Package Contents

### 1. Comprehensive Guide
- **spec-driven-development-standalone.md** - Complete implementation guide (30+ pages)
- Can be shared with customers, added to internal docs, or integrated into devin-docs

### 2. Four Ready-to-Use Playbooks
Located in `playbooks/` directory:
- **sdd_create_spec.devin.md** - Phase 1: Create specifications (WHAT/WHY)
- **sdd_create_plan.devin.md** - Phase 2: Create implementation plans (HOW)
- **sdd_create_tasks.devin.md** - Phase 3: Generate actionable task lists
- **sdd_implement_tasks.devin.md** - Phase 4: Implement with test-first approach

### 3. Integration Templates
- **AGENTS-devin-section.md** - Add to your spec-kit fork's AGENTS.md
- **example-knowledge.json** - Template for Devin Knowledge items
- **example-wiki-json.json** - Template for .devin/wiki.json configuration
- **example-pr-template.md** - PR template enforcing SDD compliance

### 4. Documentation
- **README.md** - Quick start guide and implementation checklist
- **IMPLEMENTATION-SUMMARY.md** - This file

## Key Concepts

### The Four-Layer Operating Model

**Layer 1: Organizational Policy**
- Establish constitutional principles (test-first, simplicity gates, etc.)
- Define SDD scope (which services/features require SDD)
- Fork and adapt spec-kit for your organization

**Layer 2: Repository Structure**
- Standard directory layout: `memory/constitution.md`, `specs/<feature-id>/`, `.devin/wiki.json`
- Templates for spec.md, plan.md, tasks.md
- Supporting docs: data-model.md, contracts/, quickstart.md

**Layer 3: Devin Configuration**
- **Knowledge**: Org-level SDD policies (auto-recalled when relevant)
- **Playbooks**: Phase-specific workflows with built-in guardrails
- **DeepWiki**: Auto-generated docs surfacing SDD artifacts

**Layer 4: Day-to-Day Workflows**
- Separate sessions for each phase (spec → plan → tasks → implementation)
- PR gates and review processes
- Constitutional compliance checks

### SDD Workflow Phases

**Phase 1: Specification (Spec Session)**
- Define WHAT users need and WHY
- No technology choices or implementation details
- Mark ambiguities with [NEEDS CLARIFICATION]
- Output: PR with spec.md only

**Phase 2: Planning (Plan Session)**
- Define HOW to implement the spec
- Technology choices with rationale
- Check constitutional gates
- Output: PR with plan.md and supporting docs

**Phase 3: Task Generation (Tasks Session)**
- Break plan into actionable tasks
- Mark parallelizable tasks with [P]
- Enforce test-first order
- Output: PR with tasks.md

**Phase 4: Implementation (Implementation Session)**
- Implement 3-7 tasks per session
- Follow Red-Green-Refactor (tests first!)
- Update tasks.md with completion status
- Output: PR with code, tests, and updated tasks.md

## Implementation Paths

### For Organizations Starting Fresh (your organization)

**Week 1: Setup**
1. Fork github/spec-kit to your organization
2. Adapt memory/constitution.md for your stack
3. Create Devin Knowledge items (use example-knowledge.json)
4. Create four SDD playbooks in Devin (use files in playbooks/)
5. Choose 2-3 pilot repositories
6. Set up directory structure in pilot repos

**Weeks 2-4: Pilot**
1. Run first spec session with Devin
2. Establish spec review process (PM/architect approval)
3. Run first plan session
4. Establish plan review process (technical review)
5. Run first implementation session
6. Gather feedback from team

**Weeks 5-6: Refine**
1. Update playbooks based on feedback
2. Refine Knowledge items
3. Update constitution if needed
4. Document lessons learned
5. Create internal training materials

**Weeks 7+: Expand**
1. Expand to more repositories
2. Train additional teams
3. Establish metrics (cycle time, bug rates)
4. Share success stories
5. Contribute improvements back to spec-kit

### For Organizations with Partial SDD (your organization)

**Step 1: Inventory (Week 1)**
- List all existing specification artifacts:
  - Protocol documentation (e.g., docs/json-protocol.md)
  - OpenAPI generation scripts
  - Contract testing infrastructure
  - Development workflow docs

**Step 2: Map to SDD Structure (Week 2)**
- Create specs/<feature-id>/spec.md that REFERENCES existing docs
- Don't duplicate - wrap existing artifacts in SDD structure
- Example: "See docs/json-protocol.md for WebSocket protocol details"

**Step 3: Wrap Process (Week 3)**
- Move/link OpenAPI definitions to specs/<feature-id>/contracts/
- Document codegen scripts in specs/<feature-id>/plan.md
- Update development workflow docs to reference SDD phases

**Step 4: Configure Devin (Week 4)**
- Create Knowledge items for existing practices
- Create the four SDD playbooks
- Add .devin/wiki.json to surface existing docs

**Step 5: Pilot (Weeks 5-8)**
- Choose 2-3 services for full SDD
- Apply to NEW features first (don't retrofit everything)
- Establish spec/plan review gates
- Gather feedback

**Step 6: Gradual Adoption (Ongoing)**
- New features: Full SDD from day one
- Existing features being modified: Add spec/plan retroactively
- Stable features: Leave as-is until next major change

## Critical Success Factors

### 1. Preventing Premature Implementation

**Problem**: Devin might jump straight to code without specs/plans

**Solutions**:
- Use phase-specific playbooks with explicit "Forbidden Actions"
- Separate Devin sessions for each phase
- PR templates requiring links to spec/plan/tasks
- Optional CI checks: fail if code PR lacks spec reference

### 2. Constitutional Compliance

**Problem**: Implementation might violate architectural principles

**Solutions**:
- Playbooks require reading memory/constitution.md first
- Plan playbooks include constitutional gate checks
- PR template includes compliance checklist
- Code reviews verify alignment with approved plan

### 3. Test-First Discipline

**Problem**: Tests written after implementation (or not at all)

**Solutions**:
- Implementation playbook enforces Red-Green-Refactor
- Tasks.md specifies test-first order
- PR template requires verification that tests were written first
- Constitutional principle: "No code before tests" (non-negotiable)

### 4. Team Adoption

**Problem**: Team resistance or inconsistent usage

**Solutions**:
- Start with small pilot team
- Show success stories and metrics
- Make playbooks easy to use
- Provide training and documentation
- Get leadership buy-in
- Celebrate wins publicly

## Metrics to Track

### Process Metrics
- Time from spec to production
- Number of spec/plan iterations before approval
- Percentage of features following full SDD workflow

### Quality Metrics
- Bug rate in SDD vs non-SDD features
- Test coverage for SDD features
- Number of constitutional violations

### Team Metrics
- Developer satisfaction with SDD
- Time saved on integration issues
- Knowledge sharing effectiveness

## Common Pitfalls and Solutions

### Pitfall 1: "SDD is too slow"
**Reality**: Initial investment pays off through fewer bugs and faster iterations
**Solution**: Track metrics showing reduced rework and integration issues

### Pitfall 2: "Specs become outdated"
**Reality**: Specs are versioned in Git alongside code
**Solution**: Update specs when requirements change, regenerate plans/tasks

### Pitfall 3: "Too much process overhead"
**Reality**: Playbooks automate the process
**Solution**: Use Devin playbooks to make SDD workflow fast and consistent

### Pitfall 4: "Devin doesn't follow the process"
**Reality**: Playbooks need explicit constraints
**Solution**: Use "Forbidden Actions" sections and separate sessions per phase

## Next Steps

### Immediate Actions (This Week)
1. Review the comprehensive guide (spec-driven-development-standalone.md)
2. Decide on pilot scope (which repos/teams)
3. Fork spec-kit if starting fresh
4. Schedule kickoff meeting with pilot team

### Short-Term Actions (Next 2 Weeks)
1. Set up Devin configuration (Knowledge + Playbooks)
2. Set up pilot repositories (directory structure, templates)
3. Run first SDD cycle with Devin
4. Gather initial feedback

### Medium-Term Actions (Next 2 Months)
1. Refine based on pilot feedback
2. Expand to additional teams/repos
3. Establish metrics and tracking
4. Create internal training materials

### Long-Term Actions (3+ Months)
1. Make SDD the default for all new features
2. Gradually retrofit existing features
3. Contribute improvements back to spec-kit
4. Share success stories with Devin community

## Support and Resources

### Included in This Package
- Comprehensive implementation guide
- Four ready-to-use playbooks
- Example configurations and templates
- Quick start guides for different scenarios

### External Resources
- [GitHub spec-kit repository](https://github.com/github/spec-kit)
- [Devin Documentation](https://docs.devin.ai)
- [Devin Knowledge Guide](https://docs.devin.ai/product-guides/knowledge)
- [Devin Playbooks Guide](https://docs.devin.ai/product-guides/creating-playbooks)

### Getting Help
- Review the Troubleshooting section in the main guide
- Consult your Devin customer success team
- Share feedback to improve this package
- Connect with other SDD practitioners

## Important Notes

### About the Windsurf Reddit Post
Note: We attempted to access the Windsurf SDD Reddit post but were blocked by Reddit's security. This guidance is based on spec-kit's documented practices and Devin's capabilities, not Windsurf-specific implementations.

### About the spec-kit CLI
The `specify` CLI tool can bootstrap SDD structure, but it may not be available in all Devin VM environments. This package provides manual setup instructions as an alternative.

### Customization
All templates and examples should be adapted to your organization's:
- Technology stack and frameworks
- Security and compliance requirements
- Development workflows and processes
- Team size and structure

## Version History

**Version 1.0 - November 2025**
- Initial release
- Based on spec-kit methodology
- Adapted for Devin workflows
- Includes comprehensive guide and four playbooks
- Covers both greenfield and migration scenarios

## Feedback

As you implement SDD with Devin, please share:
- What works well
- What needs improvement
- Additional playbooks or templates needed
- Success stories and metrics

This helps improve the package for future customers and contributes back to the SDD community.

---

**Ready to get started?** Begin with the README.md for quick start instructions, then dive into the comprehensive guide for detailed implementation guidance.
