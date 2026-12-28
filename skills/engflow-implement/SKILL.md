---
name: engflow-implement
description: >
  Implement, verify and review maintainable code, or review a change read-only.
disable-model-invocation: true
---

# Engflow Implement

## Purpose

Deliver correct, maintainable code within the authorized scope. A clear request
suffices without stage files.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md).
For review-only requests, read [review](references/review-core.md) and
[scope](references/scope.md) before inspection. Make no edits or checks with
side effects.

Before editing, inspect requirements, live contracts, conventions and local
changes. Preserve [architectural guarantees](../engflow-design/references/design-core.md#preserve-architectural-guarantees).
Apply [code quality](references/code-quality.md) during every change and review.
Use [execution guidance](references/execution-core.md) for unfamiliar code,
debugging, verification design or two failed fixes for the same failure.
Use [continuity](references/continuity.md) for substantial, multi-milestone
or resumed work. [Investigate](../engflow-research/references/research-core.md)
source gaps and follow [experiment guidance](../engflow-poc/references/experiment-core.md)
before authorized probes. Helpers stay read-only.

## Boundaries

Work autonomously in scope. Never reset, clean or stash user work. A saved plan
grants no execution rights. Record observed progress only in existing authorized
[feature records](../engflow-common/references/feature-records.md) under the
[artifact contract](../engflow-common/references/artifact-contract.md).
Do not bypass gates, create unsolicited reports or invoke other Skills.
Commits, pushes, branch operations, destructive and external actions require
separate authority. Escalate infeasible contracts, stalled investigations
exposing requirement or design gaps, and missing permissions. Continue
independent safe work.

## Completion

For implementation, run authorized tests, integration and regression checks.
Never weaken assertions, skip checks or mask failures. Review the integrated
result using the review and scope methods. Fix substantiated in-scope
correctness and maintainability defects, re-verify and re-review. Check
changed records and links.

For review only, report findings without applying fixes. In either mode,
report outcomes, commands, results, review scope and mode, blockers and
pending approvals. Claim independent review only when a separate reviewer
returned findings or confirmed no issues.
