# Skill: Create New Spec

## Description

Creates a new Spec-Driven Development spec from templates for a given feature.

## Usage

`/create-spec [feature-name] [brief description]`

## Steps

1. Create directory `specs/[feature-name]/`
2. Copy all templates from `specs/_templates/` into the new directory
3. Replace placeholder values in each file:
   - `[Feature Name]` → provided feature name
   - `[Date]` → current date
   - `[Description]` → provided description
4. Open `specs/[feature-name]/requirements.md` and begin filling in requirements based on the description
5. Present the initial requirements to the user for review

## Output

A new spec directory with initialized templates ready for the SDD workflow.
