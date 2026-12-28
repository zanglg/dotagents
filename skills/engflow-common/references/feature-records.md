# Shared feature records

Authoritative convention for selecting, organizing and updating Engflow feature
records across capabilities.

## Select and reuse

Resolve the target from the explicit path/ID or active conversation scope first.
For an unspecified continuation, check `Current feature` in `specs/README.md`
(or the project equivalent); ask if still ambiguous rather than guessing from
the newest directory, highest number or current Git branch.

Honor existing project paths and conventions. Otherwise use:

```text
specs/
  README.md
  NNN-short-name/
    spec.md
    design.md
    plan.md
    tasks.md       # optional
```

Create only requested, authorized documents; never add empty placeholders for
unused stages. Reuse the same feature directory across sessions. Allocate new feature
numbers above existing directories and retained index identities starting at
`001` (three digits minimum), without filling gaps or renumbering. Previews and
read-only requests create no files, reserve no numbers and leave `specs/README.md`
unchanged. When authorized creation or selection updates navigation, keep
`Current feature` in the index; recording deferred work does not switch focus.

## Ownership and persistence

Apply [persistence guidance](persistence.md) before changing any record.
Ownership identifies where a conclusion belongs. It grants no write access.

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
