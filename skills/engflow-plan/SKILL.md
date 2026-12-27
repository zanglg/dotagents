---
name: engflow-plan
description: >
  Plan delivery milestones, dependencies, tasks and verification from a goal or existing records.
disable-model-invocation: true
---

# Engflow Plan

## Purpose

Sequence deliverable outcomes. No prior Spec or Design is required.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md).
Give each milestone observable acceptance and real dependencies. Detail
near-term tasks only when useful. Use [planning guidance](references/planning-core.md)
for multiple milestones, integration risks, migrations or replanning.
Preserve IDs and valid evidence when dependencies change.

[Investigate](../engflow-research/references/research-core.md) uncertain dependencies.
Use [deliberation](../engflow-common/references/decision-core.md) for scheduling
tradeoffs. Keep work conditional on unresolved product or design decisions.

## Boundaries

Follow [feature records](../engflow-common/references/feature-records.md)
and [persistence](../engflow-common/references/persistence.md). Maintain one
task source. Silence or continuation cannot approve new commitments.
Write only authorized plans or tasks. Saving grants no execution rights.
Do not invent requirements, choose architecture, edit production code,
run mutating checks or invoke other Skills.

## Completion

Check previews and writes against the
[artifact contract](../engflow-common/references/artifact-contract.md).
Report dependencies, integrated acceptance, blockers, open decisions
and any saved path.
