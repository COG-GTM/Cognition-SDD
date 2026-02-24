# Spec-Driven Development with Devin - Implementation Package

This package contains everything you need to implement Spec-Driven Development (SDD) with Devin in your organization.

## Contents

### 1. Main Guide
- **spec-driven-development.mdx** - Comprehensive implementation guide (can be added to devin-docs or used standalone)

### 2. Playbooks (in `playbooks/` directory)
Four ready-to-use playbooks for each SDD phase:
- **sdd_create_spec.devin.md** - Phase 1: Create Feature Specification
- **sdd_create_plan.devin.md** - Phase 2: Create Implementation Plan
- **sdd_create_tasks.devin.md** - Phase 3: Generate Task List
- **sdd_implement_tasks.devin.md** - Phase 4: Implement Tasks

### 3. Integration Templates
- **AGENTS-devin-section.md** - Add this to your spec-kit fork's AGENTS.md file
- **example-knowledge.json** - Example Knowledge item for Devin
- **example-wiki-json.json** - Example .devin/wiki.json configuration
- **example-pr-template.md** - Example PR template for implementation PRs



## Two Approaches to SDD with Devin

### Approach 1: Conversational (Quick Start)
For first experiments, demos, and small teams. Give Devin plain instructions for each phase without setting up playbooks. See the main guide for detailed conversational instructions.

### Approach 2: Playbook-Based (Production Scale)
For organization-wide rollout and multiple teams. Set up Knowledge, Playbooks, and DeepWiki once, then use for all SDD work.

**Recommended Path:** Start with Approach 1 for weeks 1-2, then graduate to Approach 2 for production use.

## Optional: Windsurf + Devin Split Workflow

Since spec-kit natively supports Windsurf and Cognition owns both tools, you can use them together:
- **Windsurf**: For spec/plan authoring in the IDE (uses native `/speckit.*` commands)
- **Devin**: For implementation and delivery (uses playbooks or conversational instructions)
- **Handoff**: Via Git commits

See the main guide for detailed setup instructions.

## Quick Start

### For Organizations Starting Fresh (like your organization)

1. **Fork spec-kit**
   ```bash
   # Fork https://github.com/github/spec-kit to your organization
   ```

2. **Set up Devin Knowledge**
   - Go to Devin Settings > Knowledge
   - Create a new Knowledge item using `example-knowledge.json` as a template
   - Pin to all repos where you want SDD

3. **Create Playbooks**
   - Go to Devin Settings > Playbooks
   - Create four playbooks using the files in `playbooks/` directory
   - Share with your organization

4. **Set up pilot repositories**
   - Create `memory/constitution.md` (adapt from spec-kit)
   - Create `specs/template/` with spec.md and plan.md templates
   - Add `.devin/wiki.json` using `example-wiki-json.json`
   - Add `docs/sdd-overview.md` explaining your SDD process

5. **Run your first SDD cycle**
   - Start a Devin session with "SDD: Create Feature Specification" playbook
   - Provide a feature description
   - Review the spec PR
   - Continue through plan, tasks, and implementation phases

### For Organizations with Partial SDD (like your organization)

1. **Inventory existing artifacts**
   - List all protocol docs, API specs, codegen scripts
   - Identify which services already have specification practices

2. **Map to SDD structure**
   - Create `specs/<feature-id>/spec.md` that references existing docs
   - Move or link API definitions to `specs/<feature-id>/contracts/`
   - Document codegen in `specs/<feature-id>/plan.md`

3. **Set up Devin configuration**
   - Create Knowledge items for existing practices (see `example-knowledge.json`)
   - Create the four SDD playbooks
   - Add `.devin/wiki.json` to surface existing docs

4. **Update development workflow**
   - Add specification review gates to your process
   - Update workflow docs to reference SDD phases
   - Create PR templates that require spec/plan links

5. **Pilot and expand**
   - Choose 2-3 services for full SDD
   - Apply to new features first
   - Gradually expand to more services

## File Descriptions

### spec-driven-development.mdx
Comprehensive guide covering:
- The four-layer operating model
- Organizational policy and constitution
- Repository structure and tooling
- Devin configuration (Knowledge, Playbooks, DeepWiki)
- Day-to-day workflows and session types
- Preventing premature implementation
- Migration path for partial SDD teams
- Troubleshooting and best practices

This file can be:
- Added to devin-docs as a product guide
- Converted to plain markdown for sharing with customers
- Used as internal documentation

### Playbooks
Each playbook includes:
- **Overview**: What this phase accomplishes
- **What's Needed From User**: Required inputs
- **Procedure**: Step-by-step instructions for Devin
- **Specifications**: What "done" looks like
- **Advice and Pointers**: Best practices
- **Forbidden Actions**: Explicit constraints

To use:
1. Copy the content of each .devin.md file
2. Create a new Playbook in Devin
3. Paste the content
4. Share with your organization

### AGENTS-devin-section.md
Add this section to your spec-kit fork's AGENTS.md to document how Devin integrates with SDD. This helps teams understand:
- How Devin differs from CLI-based agents
- Which playbooks to use for each phase
- Best practices for working with Devin
- Configuration and integration points

### Example Files

**example-knowledge.json**
Template for creating organization-level Knowledge about SDD. Customize the content for your organization's specific practices and constraints.

**example-wiki-json.json**
Template for `.devin/wiki.json` that ensures DeepWiki surfaces your SDD artifacts prominently.

**example-pr-template.md**
Template for implementation PRs that enforces links to spec/plan/tasks and constitutional compliance checks.

## Implementation Checklist

### Phase 1: Setup (Week 1)
- [ ] Fork spec-kit to your organization
- [ ] Adapt constitution for your stack
- [ ] Create Devin Knowledge items
- [ ] Create four SDD playbooks in Devin
- [ ] Choose 2-3 pilot repositories
- [ ] Set up directory structure in pilot repos

### Phase 2: Pilot (Weeks 2-4)
- [ ] Run first spec session
- [ ] Establish spec review process
- [ ] Run first plan session
- [ ] Establish plan review process
- [ ] Run first implementation session
- [ ] Gather feedback from team

### Phase 3: Refine (Weeks 5-6)
- [ ] Update playbooks based on feedback
- [ ] Refine Knowledge items
- [ ] Update constitution if needed
- [ ] Document lessons learned
- [ ] Create internal training materials

### Phase 4: Expand (Weeks 7+)
- [ ] Expand to more repositories
- [ ] Train additional teams
- [ ] Establish metrics (cycle time, bug rates, etc.)
- [ ] Share success stories
- [ ] Contribute improvements back to spec-kit

## Support

For questions or issues:
- Review the main guide's Troubleshooting section
- Consult the spec-kit repository: https://github.com/github/spec-kit
- Contact your Devin customer success team
- Share feedback to improve this package

## Contributing

As you implement SDD with Devin:
- Document what works well
- Share improved playbook versions
- Contribute patterns back to the community
- Help refine this implementation package

## Version

Version 1.0 - November 2025
Based on spec-kit methodology adapted for Devin workflows
