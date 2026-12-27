---
name: engflow-refactor-assess
description: >
  Assess the benefits and risks of behavior-preserving refactoring without edits.
disable-model-invocation: true
---

# Engflow Refactor Assess

## Purpose

Identify maintenance costs that justify changing existing code.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md).
Apply [code quality](../engflow-implement/references/code-quality.md) to the
code, callers and contracts. Treat smells and size as clues. Check external
callers and dynamic dispatch before declaring code dead.

Recommend changes only when demonstrated benefits outweigh indirection,
migration and regression risks. Use [examples](references/judgment.md)
for close calls and [parallel read-only investigation](../engflow-research/references/delegation.md)
for independent subsystem checks when permitted and useful.

## Boundaries

Strictly **read-only**. Never edit sources, write reports or scratch files,
run mutating checks or invoke other Skills.

## Completion

Prioritize findings by maintenance burden. Give locations, evidence,
minimal changes, benefits, compatibility risks, checks and coverage limits.
Say when the evidence warrants no change.
