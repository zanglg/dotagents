# Shared feature records

Authoritative convention for selecting, organizing and updating Engflow feature
records across capabilities.

## Select and reuse

Use the [project documentation conventions](documentation.md) to locate
feature records and their index. Resolve the target by explicit path or ID,
then active conversation scope, then `Current feature` in the selected
index. If still ambiguous, ask. Never infer the target from branch, age
or highest number.

By default, give each feature one directory and reuse it across sessions.
Create only requested records. Never add placeholders for unused stages.
Previews and read-only requests leave files and navigation untouched.
On authorized creation or selection, maintain the feature index and
`Current feature` where applicable. Recording deferred work leaves focus
unchanged.

## Ownership and persistence

Apply [persistence guidance](persistence.md) before changing any record.
Ownership identifies where a conclusion belongs. It grants no write access.
The filenames below are defaults. Preserve project-specific equivalents.

- **Specify (`spec.md`):** behavior, scope, external constraints and observable
  acceptance. Discussion, explanation or agreement on a choice does not authorize
  a file write without a clear create/update request or existing write grant.
- **Design (`design.md`):** technical approach, binding contracts, rationale and
  supporting evidence.
- **Plan (`plan.md`):** delivery milestones, dependencies and intended tasks.
- **Implement (`plan.md` / code):** working code, observed execution checkpoints
  and milestone/feature verification results.
- **Task detail:** inline in `plan.md` by default. Use `tasks.md` only when task
  volume or multi-contributor tracking justifies it; when present, `tasks.md` is
  the sole detailed task record and `plan.md` links to it.

## Artifact representation

Use the [artifact contract](artifact-contract.md) for new records and its local
consistency check for authorized changes. This is a representation contract,
not a new stage or permission grant.

## Existing records and revisions

Existing combined documents remain valid: read and update their effective
requirement, design or planning sections in place without splitting files to
match the default layout.

Keep proposals distinct from accepted decisions, and preserve stable entity IDs. Material revisions do not inherit prior approval. Update only
sources within current write authority and note any downstream records that need
reconciliation.
