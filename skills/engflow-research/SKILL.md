---
name: engflow-research
description: >
  Investigate technical questions through source code, specifications and
  existing evidence; provide grounded conclusions without running experiments
  or changing production sources.
disable-model-invocation: true
---

# Engflow Research

## Purpose

Answer a concrete technical question from defensible source evidence without
requiring prior Skills or stage artifacts.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md) within this Skill's scope.

- Apply the [shared investigation method](references/research-core.md): inspect
  actual code paths, versions, specifications and counterevidence rather than
  relying on general assumptions.
- Match depth to the question, separating observed facts, reasoned conclusions,
  proposals and open unknowns; static inspection is not runtime verification.
- Delegate bounded sub-questions only when fresh context or parallelism helps,
  following [delegation guidance](references/delegation.md) and verifying
  consequential claims yourself.
- Return findings directly in conversation unless saving is explicitly
  requested under the [research record convention](references/records.md).

## Boundaries

Strictly source-only: do not modify code or configuration, execute tests,
builds, benchmarks or probes, invoke other Skills, or perform Git/branch
mutations.

## Completion

Deliver conclusions backed by traceable file/line evidence, material
counterevidence, version/scope context and any real access or runtime limits
(plus the saved path if requested).
