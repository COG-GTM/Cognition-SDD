# Self-Documenting Wiki Generation Workflow

This workflow guides Cascade through generating and maintaining a project wiki that stays in sync with the codebase. The wiki is auto-generated from code, specs, and documentation — ensuring it never drifts from reality.

## Trigger

Invoke this workflow to generate or update the project wiki. Usage: `/wiki-gen`

## Steps

### Step 1: Scan Project Artifacts

Collect documentation sources:

- **Specs**: All files in `specs/` directories
- **Code docs**: Docstrings, JSDoc comments, type definitions
- **README files**: Project and module-level READMEs
- **API definitions**: OpenAPI specs, GraphQL schemas, route definitions
- **Test descriptions**: Test names and descriptions (tests are documentation)
- **Rules and workflows**: Files in `.windsurf/rules/` and `.windsurf/workflows/`

### Step 2: Generate Wiki Structure

Create a wiki table of contents based on the project:

```
wiki/
├── index.md                  # Project overview and quick links
├── architecture.md           # System architecture and design decisions
├── getting-started.md        # Setup and development guide
├── api-reference.md          # Auto-generated API documentation
├── specs/                    # Rendered specs with status
│   └── [feature-name].md
├── testing-guide.md          # Testing strategy and how to run tests
├── workflows.md              # Available workflows and how to use them
└── changelog.md              # What changed and when
```

### Step 3: Generate Each Page

For each wiki page:

- Extract relevant information from code and documentation
- Format in clean, readable Markdown
- Include cross-references and links between pages
- Add code examples where helpful
- Include diagrams (Mermaid syntax) for architecture and flows

### Step 4: Validate Completeness

Check that the wiki covers:

- [ ] Every public API endpoint is documented
- [ ] Every spec has a corresponding wiki entry
- [ ] Architecture decisions are explained
- [ ] Setup instructions are accurate and tested
- [ ] Testing instructions work
- [ ] All workflows are described

### Step 5: Output

- Generate wiki files in `docs/wiki/` directory
- Create or update `docs/wiki/index.md` as the entry point
- Report what was generated and any gaps found

## Maintenance

This workflow should be run:
- After completing any spec implementation
- Before major releases
- When onboarding new team members
- When the team notices documentation drift

## Principles

- **Code is the source of truth** — the wiki reflects code, not the other way around
- **Tests are documentation** — test names and descriptions are extracted into the wiki
- **Specs drive structure** — each completed spec becomes a wiki section
- **Automate over author** — generate as much as possible from code artifacts
