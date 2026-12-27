---
name: engflow-feasibility
description: >
  Assess whether a feature can meet its constraints and whether to invest
  further. Reassess as evidence changes across sessions.
disable-model-invocation: true
---

# Engflow Feasibility

## Purpose

Judge technical feasibility separately from the value of pursuing a feature.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md)
and [assessment method](references/feasibility-core.md). Identify hard limits,
compare paths and seek counterexamples. Before deep investigation,
[delegate independent inquiries](../engflow-research/references/delegation.md)
in parallel when permitted and useful. Investigate accessible facts yourself
before asking for missing inputs or decisions.

Track which paths depend on each premise. Eliminate only the paths that
depend on a failed premise. For follow-ups or new evidence, use
[continuity](references/continuity.md) to update affected judgments across
topics in one evolving assessment.

## Boundaries

Default to read-only. Experiments and record updates each require explicit
authorization. Apply [persistence](../engflow-common/references/persistence.md)
and [record rules](references/records.md) before saving. Do not invoke other
Skills, edit production code or Git state, create feature records, adopt a
design or relax requirements.

## Completion

Lead with one [verdict and recommendation](references/judgment.md) for the
requested scope. Explain the deciding path or constraint, evidence, limits,
costs and risks. For blockers, identify the smallest check and how each outcome
changes the judgment. Report experiments, side effects and saved paths.
