---
name: engflow-research
description: >
  Answer technical questions from source code, specifications and existing observations without experiments.
disable-model-invocation: true
---

# Engflow Research

## Purpose

Explain current behavior and its limits using traceable evidence.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md)
and [investigation method](references/research-core.md). Trace actual paths,
versions and configuration. Seek counterexamples. Distinguish observations,
inferences, proposals and unknowns. Static evidence cannot prove runtime behavior.

[Delegate independent investigations](references/delegation.md) in parallel
when useful and permitted. Verify decisive claims yourself.

## Boundaries

Inspect existing sources only. Never modify code, configuration or Git state,
run tests, builds, benchmarks or probes, or invoke other Skills.
Save a [report](references/records.md) only on explicit request.

## Completion

Explain the conclusion, reasoning and counterevidence. Cite source locations,
versions and scope. Identify access or runtime limits and any saved path.
