---
name: engflow-plan
description: >
  Organize a goal and available requirements into practical milestones,
  dependencies and verification, with task detail proportional to delivery.
disable-model-invocation: true
---

# Engflow Plan

## Purpose

Own **how work will be delivered**: outcomes, dependencies and verification.
Start from sufficient context; prior Spec or Design files are optional.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md).
Define milestones by deliverable, observable acceptance and true dependencies.
Detail near-term tasks only when useful; keep distant work coarse.
Load [planning craft](references/planning-core.md) for multi-milestone work,
high technical or integration risk, migrations or replanning. Preserve stable
IDs and valid evidence; replan only affected dependencies.
Use [shared research](../engflow-research/references/research-core.md) for
material source gaps and [shared deliberation](../engflow-specify/references/decision-core.md)
for consequential scheduling choices. Keep work dependent on unresolved
product or design decisions conditional.

## Boundaries

Follow [feature records](../engflow-specify/references/feature-records.md)
for selection, paths and ownership. Apply the
[artifact contract](../engflow-specify/references/artifact-contract.md) for previews or writes.
Keep one task source of truth; write only authorized planning records.
Do not invent requirements, choose architecture, edit production
code, run mutating checks or invoke other Skills. Saving a plan is not
execution permission; silence or generic continuation does not approve
material changes to scope, strategy or commitments.

## Completion

Check applicable artifact consistency before returning previews or completing
writes. Report milestone dependencies, integrated acceptance, blockers,
open choices and saved path when applicable.
