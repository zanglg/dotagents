# Shared source-investigation method

Apply these evidence standards when answering a technical question from source
code, specifications and existing observations within the caller's task.

## Evidence standard

Ground claims in the target's actual code, first-party specifications and
recorded observations rather than general prior knowledge. Trace the governing
code paths and version/configuration conditions, seek counterevidence, and keep
contradictions visible. Distinguish observed facts, reasoned conclusions,
proposals and unknowns; static inspection is not runtime proof.

## Bounded investigation

Inspect accessible sources first and stop once the question is answered or hits
a concrete access or evidence limit. Routine local diagnosis needs no special
ceremony. For missing private facts, ask a focused question rather than guessing
and pause only dependent work. When resolving an uncertainty requires runtime
observations, propose a discriminating check and use the
[experiment method](../../engflow-poc/references/experiment-core.md) only if
execution is authorized.

## Integration and helpers

Verify consequential findings against actual sources before folding them into
the active design, plan, Spec or code task, and flag stale records that need
updates. Use [read-only delegation](delegation.md) only when independent context
or parallel search genuinely helps; helpers stay strictly read-only.
