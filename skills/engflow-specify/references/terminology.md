# Engflow terminology and identity

Use established project terminology first. Otherwise use these canonical
terms in new engineering artifacts. Preserve source symbols, quotations,
external terms and existing identifiers.

| Term | Meaning |
| --- | --- |
| Feature | Scoped engineering objective with an intended outcome. |
| Requirement | Required behavior or constraint. |
| Specification (Spec) | Record of intended behavior, scope and acceptance. |
| Design | Technical solution, binding contracts and rationale. |
| Plan | Delivery outcomes, dependencies and intended work. |
| Milestone | Delivery outcome with observable completion criteria. |
| Task | Actionable and verifiable unit of work. |
| Acceptance Criterion | Observable condition assessing requirement satisfaction. |
| Binding Contract | Effective guarantee implementation must preserve. |
| Invariant | Property that must hold under specified conditions. |
| Illustrative Detail | Example that does not bind implementation. |
| Open Question | Missing knowledge or clarification, rather than a policy choice. |
| Open Decision | Material choice not yet settled by its decision owner. |
| Proposal | Candidate direction not yet adopted. |
| Assumption | Unverified premise provisionally used in reasoning. |
| Risk | Uncertain condition or event with possible adverse impact. |
| Issue | Known concrete problem. |
| Blocker | Condition preventing specified work from proceeding. |
| Evidence | Traceable observation or source supporting a conclusion. |
| Deferred | Confirmed work excluded from current delivery, not a rejected proposal. |

A question may expose a decision; a risk may become an issue; an issue may
block work. These are not interchangeable labels. Keep adoption, persistence,
execution and verification distinct. An adopted choice does not itself grant
permission to write or execute.

MUST / MUST NOT express mandatory behavior; SHOULD expresses a recommendation
with justified exceptions; MAY expresses permission or an option.

## Identity

Default formats for new entities when no project convention exists:

| Entity | Example | Scope |
| --- | --- | --- |
| Requirement | `REQ-001` | Feature |
| Milestone | `M-001` | Feature |
| Task | `T-001` | Feature |
| Question | `Q-001` | Feature, when durably referenced |
| Decision | `D-001` | Feature, when durably referenced |

Use a fixed uppercase prefix, hyphen and positive decimal sequence padded to
at least three digits. Allocate above known existing and retained IDs in the
same entity type and feature namespace; qualify cross-feature references.
Follow [feature records](feature-records.md) for feature identity.

Never renumber for display, reuse retired identities for unrelated entities,
or encode mutable state in IDs. Preserve legacy IDs; use existing project
conventions for new records. Report unresolved collisions or aliases rather
than guessing. Use one authorized writer per record by default. If concurrent
writers are needed, reconcile against the latest effective record before
assigning or saving IDs; resolve collisions with the owning writer, not by
renumbering established entities. Read-only discussion and previews reserve
no IDs. Question and decision IDs are optional
for independently referenced durable items; do not create a separate ledger.

Check changed records and direct references for canonical terminology, ID
stability, uniqueness and meaning before completion. Correct only within
authorized scope; report conflicts owned elsewhere.
