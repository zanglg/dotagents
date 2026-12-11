---
name: engflow-implement
description: >
  Implement correct, maintainable code within current scope, validate the
  result, and review it while preserving existing user work.
disable-model-invocation: true
---

# Engflow Implement

## Purpose

Own **correct, maintainable code and observed evidence**. Execute autonomously from a
clear request, Spec or plan; optional stage files are not prerequisites.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md).
For review-only work, load [review](references/review-core.md) and
[Git scope](references/scope.md) before inspection; stay read-only, including
checks with side effects (do not run them).
Before editing, inspect the target, effective requirements, live contracts,
repository conventions and existing user changes.
Load [execution craft](references/execution-core.md) for unfamiliar code,
non-trivial debugging, verification design or two failed fix attempts on the
same failure.
Preserve [architectural guarantees](../engflow-design/references/design-core.md#preserve-architectural-guarantees)
(state ownership, responsibilities and invariants), not illustrative layouts.
Apply the [code-quality method](references/code-quality.md) throughout coding
and review, including simple changes. Prefer clear intent, cohesive
responsibilities, explicit state ownership and the simplest sufficient structure.
Avoid unnecessary indirection, speculative abstractions and unrelated cleanup.
Code, refactor and diagnose within scope without routine check-ins.
Never weaken assertions, skip checks or mask failures to pass tests.
Run proportionate authorized tests, integration and regression checks.
Review the integrated result using review and scope methods, fix
substantiated in-scope correctness and maintainability defects and re-verify.
Load [continuity](references/continuity.md) for substantial, multi-milestone
or resumed work.
Use [shared research](../engflow-research/references/research-core.md) for
material source gaps and [experiment guidance](../engflow-poc/references/experiment-core.md)
before authorized probes. Helpers stay read-only.

## Boundaries

Preserve user work; do not reset, clean or stash it. Follow
[feature records](../engflow-specify/references/feature-records.md).
Record observed progress in existing authorized plan or task records using
the [artifact contract](../engflow-specify/references/artifact-contract.md).
Do not expand scope, bypass gates, create unsolicited reports or invoke
other Skills. A saved plan does not grant execution permission. Commits,
pushes, branch operations, and destructive or external actions require
separate authorization.
Escalate infeasible binding contracts, stalled investigation exposing a
requirement/design gap, or separate authority needs; continue independent
safe work.

## Completion

Completion requires correct and maintainable changed code, preserved binding
guarantees, and resolution of material in-scope quality findings or explicit
reporting of blockers. Passing tests alone is insufficient.
Check changed records and direct references. Report delivered behavior or
review findings, actual checks with commands and results where applicable,
review scope and mode, and material verification or approval limits. Claim
independent review only on a returned separate review.
