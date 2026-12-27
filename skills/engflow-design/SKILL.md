---
name: engflow-design
description: >
  Develop or reconsider a technical solution, its contracts and tradeoffs.
disable-model-invocation: true
---

# Engflow Design

## Purpose

Explain how the solution should work given the request, requirements and live
system. A prior Spec is optional.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md).
Use [deliberation](../engflow-common/references/decision-core.md) for architecture
and public contract choices that affect others. Evaluate reopened proposals
against existing guarantees.

Use the [design method](references/design-core.md) for tradeoffs, binding
contracts, failures, migrations or feasibility gaps. When structure is uncertain,
[walk a minimal skeleton](references/design-core.md#reason-through-an-evolving-skeleton).
[Trace guarantees](references/design-core.md#preserve-architectural-guarantees)
separately from examples and proposals. Include a blueprint when it clarifies
feasibility or exposes drift. Check [evidence](references/design-core.md#evidence-and-readiness)
for unresolved premises.

## Boundaries

Follow [feature records](../engflow-common/references/feature-records.md)
and [persistence](../engflow-common/references/persistence.md). Keep previews
in conversation. Write only authorized Design content. Do not invent
requirements, assign tasks, edit production code, run unauthorized probes
or invoke other Skills.

## Completion

Check previews and writes against the
[artifact contract](../engflow-common/references/artifact-contract.md).
Explain the solution, rationale, tradeoffs, risks and verification needs.
Report saved paths and affected downstream records.
