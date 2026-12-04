---
name: engflow-implement
description: >
  Implement accepted behavior within current scope, validate the result, and
  perform evidence-based code review while preserving existing user work.
disable-model-invocation: true
---

# Engflow Implement

## Purpose

Own **working code and observed evidence**. Execute end-to-end autonomously
from a clear request, Spec or plan without requiring optional stage files.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md) within this Skill's scope.

- For review-only requests, load the [review method](references/review-core.md)
  and [Git scope guidance](references/scope.md) before inspecting the change.
  Stay read-only: do not edit files or run checks with side effects.
- Inspect the target, repository conventions, effective requirements, contracts
  and existing user changes before editing. Load
  [execution craft](references/execution-core.md) when calibrating to an
  unfamiliar area, debugging non-trivial failures, designing verification
  checks, or after two failed fix attempts on the same failure.
- Trace changed code against
  [effective architectural guarantees](../engflow-design/references/design-core.md#preserve-architectural-guarantees):
  preserve state ownership, decision boundaries and invariants even when
  signatures and tests pass, while adapting illustrative names or layouts
  freely.
- Execute coding, local refactoring, ordinary fault diagnosis and test writing
  autonomously without routine check-ins or duplicate task trackers. Never
  weaken assertions, skip checks or mask failures to turn tests green.
- Run proportionate authorized tests, integration and regression checks, load
  the review and scope methods to review the integrated result, fix
  substantiated in-scope defects and re-verify before reporting completion.
  Report independent review only if an actual separate reviewer returned
  evidence.
- For substantial, multi-milestone or resumed work, load
  [continuity guidance](references/continuity.md) to reconcile checkpoints,
  live source state and test freshness.
- Escalate to the user only when an effective binding contract proves
  infeasible, stalled root-cause investigation exposes a requirement or design
  gap, or an action needs separate external, destructive or publication
  authority; continue independent safe work meanwhile.

## Boundaries

Follow [feature records](../engflow-specify/references/feature-records.md),
recording observed progress in an existing authorized `plan.md` or task record
using the [artifact contract](../engflow-specify/references/artifact-contract.md) while
preserving existing user work without resetting, cleaning or stashing it. Do
not expand requested scope, bypass explicit approval gates, write unsolicited
reports or invoke other Skills. A saved plan alone is not execution permission,
and commits, pushes, branch operations or external side effects require
separate authorization. Use the
[shared research method](../engflow-research/references/research-core.md) for
consequential source gaps and the
[shared experiment method](../engflow-poc/references/experiment-core.md) before
running authorized probes (keeping helpers strictly read-only).

## Completion

Check changed records and direct references against the artifact contract.
Scale the report to the change: state delivered and verified behavior, actual
commands and results, review target and mode, and any concrete unverified areas
or pending approvals.
