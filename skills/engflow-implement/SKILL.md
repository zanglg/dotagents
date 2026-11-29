---
name: engflow-implement
description: >
  Implement accepted behavior within current scope, validate the result, and
  perform evidence-based code review while preserving existing user work.
disable-model-invocation: true
---

# Engflow Implement

## Purpose

Own **working code and observed evidence**. Start from a clear request, Spec
or plan; optional stage documents are not prerequisites.

## Principles

- For review-only requests, load the [review method](references/review-core.md)
  and [Git scope guidance](references/scope.md) before inspecting the change.
  Stay read-only: do not edit files or run checks with side effects.
- Inspect the target, current repository state, effective requirements,
  contracts and existing user changes before editing. Load
  [execution craft](references/execution-core.md) when calibrating to an
  unfamiliar area, debugging non-trivial failures, designing verification
  checks, or after two failed fix attempts on the same failure.
- Trace changed code against
  [effective architectural guarantees](../engflow-design/references/design-core.md#preserve-architectural-guarantees).
  Check who owns state, where consequential decisions are made, and where
  invariants are enforced—even if public signatures and tests still pass.
  Treat illustrative names, layouts and skeletons as guidance, not obligations.
- Deliver the agreed behavior with routine implementation decisions made
  locally. Decompose near-term work only as needed; do not create a duplicate
  task or progress system. Never weaken assertions, skip checks or mask
  failures to turn tests green.
- For implementation, run proportionate authorized tests, integration and
  regression checks. Load the same review and scope methods to review the
  change and integrated result before reporting completion.
- Report independent review only if an actual separate reviewer returned evidence.
- For substantial, multi-milestone or resumed work, load
  [continuity guidance](references/continuity.md) to reconcile checkpoints,
  current source, outstanding operations and test freshness.
- When the implementation requires a consequential change to an effective
  design contract, explain evidence, options and impact; reconcile the design
  decision with appropriate authority before continuing affected work.
- Diagnose ordinary faults autonomously. For consequential design gaps, show
  evidence and alternatives, stop speculative changes to affected work and seek
  the needed decision. Continue independent authorized work when safe.

## Boundaries

Follow [feature records](../engflow-specify/references/feature-records.md).
Implement owns code and observed progress, normally in `plan.md` or the
authorized task record. Preserve user work: do not reset, clean or stash it
for convenience. A saved plan does not grant execution permission.

Do not expand scope, override user intent or bypass review/approval gates.
Privileged, destructive or external effects need adequate permission. Commit,
push, branch/worktree management and publication need separate authorization.
For consequential source-evidence gaps, use the
[shared research method](../engflow-research/references/research-core.md).
Before running any experimental probe, read and apply the
[shared experiment method](../engflow-poc/references/experiment-core.md) within
current authority. Keep mutating probes with the implementing agent; helpers
remain read-only. Reading a method invokes no other Skill.

## Completion

Report delivered versus verified behavior, actual commands and results, the
review target and mode, unverified areas, remaining risks and pending approvals.
Never treat a task checkbox or stale evidence as proof of completion.
