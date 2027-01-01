# Project documentation conventions

Resolve paths and formats only when locating, previewing or saving records.
Each Skill works directly from a prompt without initialization. Never run
Init implicitly. A convention grants no permission to write or execute.

For each record type, resolve path and format separately. Use explicit user
instructions first, then project guidance (including `docs/README.md` and
any referenced templates), then established practice. Use the defaults
below only for missing choices. Preserve existing records, IDs and layouts
in place. A one-off destination does not change future defaults.

| Record | Default path relative to project root | Default format |
| --- | --- | --- |
| Feature index | `docs/features/README.md` | Feature links and Current feature |
| Feature | `docs/features/NNN-short-name/` | [Spec, Design, Plan and optional Tasks](artifact-contract.md) |
| Research | `docs/research/NNN-short-name.md` | [Optional outline](../../engflow-research/assets/research.md) |
| Feasibility | `docs/feasibility/NNN-short-name.md` | [Assessment outline](../../engflow-feasibility/assets/feasibility.md) |
| PoC | `docs/poc/NNN-short-name/report.md` | Premise, setup, commands, observations and limits |

Keep established roots such as `specs/` with their indexes. Derive the
feature index from the selected feature root (e.g. `specs/README.md`).
Do not create a parallel tree or migrate history. If competing roots or
templates remain ambiguous, clarify only the affected choice before proceeding.

Reuse records for continuing work. For new numbered records, allocate above
existing and retained numbers within each independent series, starting at
`001` with at least three digits. Never fill gaps or overwrite collisions.
Create directories only for authorized content. Previews reserve no numbers.
