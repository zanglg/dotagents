# Engflow shared foundation

This directory contains group-wide engineering principles, terminology and
contracts used by Engflow capabilities. It is a resource package, not an
invocable Skill; it intentionally has no `SKILL.md` entrypoint.

## Shared foundations

- [Engineering principles](references/principles.md): common standards for
  reasoning and action.
- [Terminology and identity](references/terminology.md): canonical concepts
  and stable identifiers.
- [Documentation conventions](references/documentation.md) resolve project paths,
  formats and defaults with or without Init.
- [Feature records](references/feature-records.md): ownership, selection and
  persistence of engineering records.
- [Artifact contract](references/artifact-contract.md): structure and
  consistency rules for durable artifacts.
- [Shared deliberation](references/decision-core.md): judgment for
  consequential choices.
- [Persistence](references/persistence.md) covers when a conclusion or an
  explicitly requested draft can be saved.

## Ownership

This package owns cross-capability foundations. Specialist methods remain
with the capability that owns them. Skills borrow references as needed;
reading a method does not invoke another Skill or expand the caller's
authority.

Install this directory alongside all Engflow Skill directories so sibling
references resolve.
