# Technical design

Start with the simplest change consistent with requirements, live behavior
and local contracts. Resolve reversible details. Use [deliberation](../../engflow-common/references/decision-core.md)
for consequential choices. When a decision changes, trace affected callers,
acceptance and milestones before [recording it](../../engflow-common/references/persistence.md).

## Reason through an evolving skeleton

When structure or integration is uncertain, sketch the smallest end-to-end
path that could satisfy the requirements. Derive responsibilities, state
ownership and invariants from required behavior. Challenge inherited
structure where it adds cost or blocks a viable alternative.

Walk critical success, boundary, failure and recovery scenarios through the
same model. Locate each guarantee and check that collaborators can uphold
it, including under concurrency and partial failure. Look for circular
prerequisites and gaps in object lifetimes or decision ownership.

Check premises that could invalidate the design first. Static consistency
cannot prove runtime feasibility. Use [evidence](#evidence-and-readiness)
and require execution authority for probes. If a premise fails, reconsider
the structure and walk affected paths again. Compare alternatives including
compatibility and migration costs. Preserve settled choices
unless their owner changes them.

The skeleton can stay in reasoning. It requires no scaffold or production
code. In the single feature-level `design.md`, use Topic subsections for
material choices. Include an optional implementation blueprint only when
it clarifies feasibility or helps detect drift.

## Preserve architectural guarantees

Distinguish what Implement must preserve from what it may choose.

- Binding guarantees include accepted contracts, responsibility boundaries,
  state ownership and invariants, including decisions delegated to the agent.
- Illustrative names, layouts and pseudocode may change freely within those
  guarantees. Open proposals carry no obligation.

For example, if the event log must allocate sequence numbers atomically
on append, moving allocation into independent producers violates the
contract even if signatures and tests stay unchanged.

## Failure and blast radius

Trace timeouts, retries, idempotency and recovery across affected boundaries.
For compatibility and evolution, plan safe transitions for existing callers,
stored data and wire formats. Specify retirement conditions for temporary
shims and superseded paths.

## Evidence and readiness

Check disputed behavior and version limits against [sources](../../engflow-research/references/research-core.md).
Use [bounded experiments](../../engflow-poc/references/experiment-core.md)
only with execution authority. Design and preview requests alone grant none.
Keep helpers read-only, use one probe writer and confirm processes have
stopped before editing.

Report evidence, conditions, affected records and remaining uncertainty.
Keep dependent work conditional. Implement should be able to follow the
critical paths and preserve guarantees without rediscovering the architecture.
