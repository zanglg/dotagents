---
name: engflow-init
description: Initialize, preview or update project documentation conventions for Engflow.
disable-model-invocation: true
---

# Engflow Init

Apply the [engineering principles](../engflow-common/references/principles.md).
Inspect project instructions, indexes, representative records and templates.
Resolve [documentation conventions](../engflow-common/references/documentation.md)
for each record type. Preserve existing choices. Ask only about material
conflicts that the available evidence cannot resolve.

On initialization, record the agreed paths, naming and numbering, index
location and delivery formats in the existing project guide or, by default,
a single Engflow section of `docs/README.md`. Include a compact outline or
point to project templates. Use the [feature contract](../engflow-common/references/artifact-contract.md)
and [record ownership](../engflow-common/references/feature-records.md)
for missing defaults. Keep the guide usable outside the skill installation.

Preview and discussion are read-only. For requested writes, follow
[persistence](../engflow-common/references/persistence.md). Update only
the relevant guide content and explicitly requested templates. Preserve
unrelated text. Do not duplicate sections, rewrite unchanged files, migrate
records, allocate IDs, change feature selection or create empty directories.
Never start downstream tasks or invoke other Skills.

Check paths and template references. Report the guide location, adopted
defaults, preserved exceptions and unresolved choices.
