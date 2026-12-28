---
name: engflow-converge
description: >
  Check alignment across requirements, decisions, delivery records, code and validation evidence.
disable-model-invocation: true
---

# Engflow Converge

## Purpose

Identify gaps between intended behavior and verified delivery.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md).
Resolve scope, revision and authoritative records without guessing from the
latest directory or branch. Use [assessment](references/assessment.md) to trace
requirements through contracts, milestones, code and current evidence.
Proceed without optional records if the baseline suffices. Check terminology,
IDs and structure against the [artifact contract](../engflow-common/references/artifact-contract.md).

## Boundaries

Read-only. Use [feature records](../engflow-common/references/feature-records.md)
only to locate sources. Never edit files, run tests, builds or probes,
start workers or invoke other Skills.

## Completion

Return one status (`BLOCKED`, `GAPS_FOUND`, `PARTIAL` or `CONVERGED`), scope,
revision and coverage limits. Separate confirmed gaps, authority blockers,
evidence limits and accepted exceptions. Prioritize findings with impact,
confidence, location and owner. Include a full matrix only on request.
