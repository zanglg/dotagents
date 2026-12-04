---
name: engflow-plan
description: >
  Organize a goal and available requirements into practical milestones,
  dependencies and verification, with task detail proportional to delivery.
disable-model-invocation: true
---

# Engflow Plan

## Purpose

Own **how work will be delivered**: milestone sequencing, dependencies and
verification checks, without choosing architecture or executing code. Start
from available context; prior Spec or Design files are optional.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md) within this Skill's scope.

- Derive milestones from outcomes, real prerequisite edges and acceptance
  using existing code and records. For each milestone, state its deliverable,
  observable check and true dependencies so independent versus sequential work
  is clear. Load [planning craft](references/planning-core.md) for
  multi-milestone work, high integration risk, migrations or replanning.
- Keep milestones as the default unit; break down near-term tasks only when
  needed to clarify dependencies or checks, leaving distant milestones coarse.
- Maintain one task source of truth: inline in `plan.md` by default, or a
  separate `tasks.md` only when justified and authorized.
- Settle routine scheduling locally. Keep work gated on open product or design
  choices explicitly conditional rather than guessing their answers. Use
  [shared deliberation](../engflow-specify/references/decision-core.md) for
  consequential scheduling choices within Plan's authority.
- Replan only the affected dependency subgraph when inputs change, preserving
  stable IDs and valid execution evidence. Use the
  [shared research method](../engflow-research/references/research-core.md)
  for consequential source gaps.

## Boundaries

Follow [feature records](../engflow-specify/references/feature-records.md) and
maintain only authorized planning files (normally `plan.md`), keeping previews
conversational. Apply the [artifact contract](../engflow-specify/references/artifact-contract.md)
to requested Plan previews or writes and check it before completion.

Do not invent requirements, settle consequential architecture, edit production
code, run mutating checks or invoke other Skills. Saving a plan does not
authorize execution, and silence or generic continuation does not approve
material changes to scope, delivery strategy or commitments.

## Completion

Present a practical delivery route with real dependencies, milestone and
integrated acceptance checks, and any conditional or blocked items, reporting
the saved path (if written) and open decisions concisely.
