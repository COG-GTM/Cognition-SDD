# SDD Phase 1: Create Feature Specification

## Overview
Create a feature specification that defines WHAT users need and WHY, without specifying HOW to implement it.

## What's Needed From User
- High-level feature description
- Business context and goals
- Any known constraints (performance, security, compliance)

## Procedure
1. Read `memory/constitution.md` to understand our architectural principles
2. Determine the next feature number by scanning `specs/` directory (e.g., if 002 exists, use 003)
3. Create a new branch: `feature/spec-<feature-id>-<slug>` (e.g., `feature/spec-003-chat-system`)
4. Create directory: `specs/<feature-id>-<slug>/`
5. Copy `specs/template/spec.md` to `specs/<feature-id>-<slug>/spec.md`
6. Fill in the specification template with:
   - Feature overview and business goals
   - User stories with acceptance criteria
   - Non-functional requirements (performance, security, etc.)
   - Success metrics
7. Mark ALL ambiguities with `[NEEDS CLARIFICATION: specific question]`
8. Create a list of clarification questions for the user
9. Commit only the spec.md file and create a PR
10. In the PR description, include:
    - Link to the spec file
    - Summary of what the feature does
    - List of clarification questions (if any)

## Specifications
- The spec.md file must exist in `specs/<feature-id>-<slug>/`
- The spec must use the template structure
- All ambiguities must be marked with `[NEEDS CLARIFICATION]`
- PR must only touch files in `specs/` directory - no code changes

## Advice and Pointers
- Focus on WHAT users need and WHY they need it
- Do NOT mention specific technologies, frameworks, or implementation approaches
- Think in terms of user outcomes, not technical solutions
- If the user's description is vague, ask clarifying questions rather than making assumptions
- Use concrete examples in user stories to make requirements testable

## Forbidden Actions
- Do NOT edit any source code files
- Do NOT edit test files
- Do NOT edit infrastructure or configuration files
- Do NOT mention specific frameworks, libraries, or technologies in spec.md
- Do NOT implement anything - this is specification only
