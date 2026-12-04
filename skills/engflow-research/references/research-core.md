# Shared source-investigation method

Research exists to reduce uncertainty and establish defensible knowledge of
reality. Begin with the question, not a preferred answer. Apply this method
within the caller's task and authority; the Research entrypoint is one way
to use it.

## Evidence standard

Identify sources governing actual behavior: versioned source, first-party
specifications, effective configuration and existing observations. Trace
mechanisms, relationships, ownership, lifetimes, execution paths and boundary
conditions as relevant. Distinguish documented intent from implementation
and static inspection from runtime proof.

Seek evidence that could invalidate the conclusion. Reconcile conflicting
sources by scope, version and authority. Separate observation, deduction,
assumption, hypothesis, proposal and unknown. Support consequential claims
with traceable locations, relevant environment and reasoning.

## Bounded investigation

Scale depth to uncertainty, consequence and cost of being wrong. Inspect
accessible sources before asking the user; routine diagnosis needs no special
ceremony. Stop when the question is adequately answered or a concrete
evidence boundary is reached. Ask for missing private facts only when material
and pause only dependent work.

When a runtime premise cannot be settled by sources, identify a discriminating
observation and use the
[experiment method](../../engflow-poc/references/experiment-core.md) only if
execution is authorized. Research does not establish user intent or normative
choices; use [deliberation](../../engflow-specify/references/decision-core.md)
within the caller's authority when needed.

## Integration and helpers

Return findings, evidence, reasoning, counterevidence and limits at the depth
needed by the caller. Use [read-only delegation](delegation.md) only when
independent context or parallel search adds value. Verify consequential claims
against sources before relying on them; recheck after relevant changes.
Flag stale records. Persistence, execution and report ownership remain with
the active caller.
