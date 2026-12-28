---
name: engflow-poc
description: >
  Plan or run a bounded technical experiment and report reproducible evidence.
disable-model-invocation: true
---

# Engflow PoC

## Purpose

Use the smallest experiment that can distinguish competing outcomes.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md)
and [experiment method](references/experiment-core.md). Define the premise,
expected observations, scope and budget first. Keep mutating runs single-writer.
Distinguish support, refutation, inconclusive evidence and harness failure.

## Boundaries

Run only explicitly authorized probes. Design, planning, read-only and save
requests grant no execution rights. Temporary experiment files grant no
permission to change production code or Git state. Do not invoke other Skills.
Save a [report](references/records.md) only on explicit request.

## Completion

For planning, explain how to interpret the proposed observations. After a run,
report the verdict, limits, commands, inputs, environment, results, relevant
failed trials, retained paths, side effects and gaps for production use.
