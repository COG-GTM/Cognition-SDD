# Devin Section for AGENTS.md

Add this section to your spec-kit fork's `AGENTS.md` file:

---

## Devin

**Devin** is an AI software engineer that works through the Devin web application and API rather than as a local CLI tool. Devin operates in a full development environment with access to shell, editor, browser, and Git.

### Using Devin with Spec-Driven Development

When working in repositories that follow SDD:

1. **Always use SDD playbooks** instead of ad-hoc prompts:
   - `SDD: Create Feature Specification` for spec phase
   - `SDD: Create Implementation Plan` for planning phase
   - `SDD: Generate Task List` for task generation
   - `SDD: Implement Tasks` for implementation phase

2. **Before starting any feature work:**
   - Check if `specs/<feature-id>/` exists
   - Read `memory/constitution.md` to understand architectural principles
   - Verify spec and plan are approved before implementing

3. **Key rules for humans working with Devin:**
   - Never ask Devin to implement without an approved spec and plan
   - Review spec PRs before plan PRs, and plan PRs before code PRs
   - Use separate Devin sessions for each phase (spec → plan → tasks → implementation)
   - Provide clear task boundaries (e.g., "implement tasks 1-4")

4. **Devin-specific SDD features:**
   - **Knowledge**: Org-level SDD policies automatically recalled when relevant
   - **Playbooks**: Reusable SDD phase workflows with built-in guardrails
   - **DeepWiki**: Auto-generated documentation that surfaces specs/ and constitution

### Configuration

Devin's SDD configuration lives in three places:

- **Organization Knowledge**: SDD policies and principles (auto-recalled)
- **Playbooks**: Phase-specific workflows (selected per session)
- **Repository files**: `.devin/wiki.json` for DeepWiki steering

### Directory Structure

While Devin doesn't use a local command directory like other agents, you can optionally create `.devin/commands/` in your repositories for consistency. However, the primary integration points are Knowledge and Playbooks configured through the Devin web application.

### Best Practices

- Use separate Devin sessions for each SDD phase to maintain clear boundaries
- Always attach the appropriate playbook when starting a session
- Review Devin's output at each phase before proceeding to the next
- Keep specs and plans in version control alongside code
- Use PR templates that require links to spec/plan/tasks files

### Example Workflow

```bash
# Phase 1: Create Specification
# Start a Devin session with the "SDD: Create Feature Specification" playbook
# Provide: Feature description and business context
# Output: PR with specs/003-chat-system/spec.md

# Phase 2: Create Plan (after spec is approved)
# Start a new Devin session with the "SDD: Create Implementation Plan" playbook
# Provide: Path to approved spec (specs/003-chat-system/spec.md)
# Output: PR with specs/003-chat-system/plan.md and supporting docs

# Phase 3: Generate Tasks (after plan is approved)
# Start a new Devin session with the "SDD: Generate Task List" playbook
# Provide: Path to approved plan (specs/003-chat-system/plan.md)
# Output: PR with specs/003-chat-system/tasks.md

# Phase 4: Implement (after tasks are approved)
# Start a new Devin session with the "SDD: Implement Tasks" playbook
# Provide: Path to tasks and which tasks to implement (e.g., "tasks 1-4")
# Output: PR with implementation code, tests, and updated tasks.md
```

### Integration with Devin's Features

**Knowledge Management:**
Create organization-level Knowledge items that explain your SDD process. Use trigger descriptions like "spec-driven development", "spec-kit", "feature specifications" to ensure Devin recalls this context when relevant.

**Playbooks:**
The four SDD playbooks should be created in your Devin organization and shared with your team. Each playbook enforces phase-specific constraints (e.g., no code changes during spec phase).

**DeepWiki:**
Add `.devin/wiki.json` to your repositories to ensure DeepWiki surfaces your specs/ directory and constitution prominently in the generated documentation.

### Preventing Premature Implementation

Devin's playbook system helps prevent jumping to implementation:

- Spec and Plan playbooks explicitly forbid touching source code
- Implementation playbook requires reading spec/plan/tasks first
- Separate sessions for each phase create natural review gates
- PR templates can enforce links to spec/plan/tasks files

### Support and Resources

- [Devin Documentation](https://docs.devin.ai)
- [Devin Knowledge Guide](https://docs.devin.ai/product-guides/knowledge)
- [Devin Playbooks Guide](https://docs.devin.ai/product-guides/creating-playbooks)
- [DeepWiki Documentation](https://docs.devin.ai/work-with-devin/deepwiki)
