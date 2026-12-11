---
name: engflow-refactor-assess
description: >
  Assess existing code for behavior-preserving refactoring with evidence-backed
  maintenance benefit, compatibility risks and no file modifications.
  Use only on explicit assessment request.
disable-model-invocation: true
---

# Engflow Refactor Assess

## Purpose

Evaluate whether existing code warrants behavior-preserving refactoring based on
demonstrated maintenance burden and risk.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md) within this Skill's scope.

- Apply the shared [code-quality method](../engflow-implement/references/code-quality.md)
  as assessment criteria, not as implementation authority.
- Inspect target code alongside callers, contracts and real maintenance pain,
  recommending only changes whose net benefit outweighs indirection, migration
  cost and regression risk.
- Treat code smells and size metrics as cues rather than automatic defects;
  recommending no change is valid when existing code is clear enough.
- Account for external callers and dynamic dispatch -- absent local references
  alone do not prove dead code.
- Ground proposals in source evidence, using
  [judgment examples](references/judgment.md) for close calls and
  [read-only delegation](../engflow-research/references/delegation.md) when
  parallel source lookup helps.

## Boundaries

Strictly **read-only**: do not edit sources, write report/scratch files, run
mutating checks or invoke other Skills.

## Completion

Report supported, prioritized recommendations (location, concrete burden,
minimal change, expected benefit, compatibility risks and verification checks)
and coverage limits, or state clearly that no refactor is justified.
