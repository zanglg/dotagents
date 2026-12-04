---
name: engflow-converge
description: >
  Read-only assessment of alignment among effective requirements, technical
  decisions, delivery records, implementation and current validation evidence.
  Invoke only on explicit request.
disable-model-invocation: true
---

# Engflow Converge

## Purpose

Assess read-only alignment across effective requirements, technical contracts,
delivery records, code and current validation evidence.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md) within this Skill's scope.

- Resolve the explicit target scope, revision and authoritative records first;
  never guess from the newest directory or current branch alone.
- Trace requirements through applicable contracts, milestones, actual code and
  freshness-checked test evidence using the
  [assessment method](references/assessment.md). Missing optional stage files do
  not block an otherwise sufficient baseline.
- Separate confirmed coverage gaps, authority blockers, evidence limits and
  accepted exceptions, assigning each actionable gap to its owning record or
  activity. Assess terminology, identity and applicable structure using the
  [artifact contract](../engflow-specify/references/artifact-contract.md).

## Boundaries

Strictly **read-only**: use [feature records](../engflow-specify/references/feature-records.md)
only to locate sources. Do not edit files, run tests/builds/probes, start
workers or invoke other Skills.

## Completion

Return one primary status (`BLOCKED`, `GAPS_FOUND`, `PARTIAL` or `CONVERGED`)
with the inspected scope/revision, prioritized findings (impact, confidence,
location and owner) and any coverage limits, including a full matrix only when
a full assessment was requested.
