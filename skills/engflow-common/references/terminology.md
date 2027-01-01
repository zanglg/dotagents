# Engflow terminology and identity

Prefer project terminology. Preserve source symbols, quotations, external
terms and IDs. Keep these distinctions in records and reviews.

- A binding contract constrains implementation. An illustrative detail
  may vary. A proposal remains open until adopted.
- An open question needs information. An open decision needs a choice.
  Evidence can test an assumption. It cannot authorize a decision.
- A risk may become an issue. A blocker prevents specific work.
  Deferred work is confirmed but outside current delivery.
- Adoption, permission to write, execution and verification are separate.
- MUST and MUST NOT bind. SHOULD allows justified exceptions. MAY permits.

## Identity

Default formats for new entities when no project convention exists:

| Entity | Example | Scope |
| --- | --- | --- |
| Requirement | `REQ-001` | Feature |
| Milestone | `M-001` | Feature |
| Task | `T-001` | Feature |
| Question | `Q-001` | Feature, when durably referenced |
| Decision | `D-001` | Feature, when durably referenced |

Follow [feature records](feature-records.md) for feature identity. Qualify
cross-feature references. Preserve legacy IDs. Within each feature and type,
allocate above all known current and retired IDs using the uppercase prefix,
hyphen and a positive number padded to at least three digits. Never recycle,
renumber for display or encode status. Previews reserve nothing. Question
and decision IDs are optional for durable references. Do not create a
separate ledger.

Default to one authorized writer per record. Concurrent writers must reconcile
with the latest record before allocating or saving. Resolve collisions with
the owner while preserving established IDs. Check changed records and direct
references for uniqueness, stability and meaning. Report unresolved aliases,
collisions and conflicts outside scope.
