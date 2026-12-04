---
name: engflow-poc
description: >
  Test a technical premise with a minimal authorized experiment and return
  reproducible evidence. Use on explicit experiment request; not production
  implementation or implicit execution from Design/Plan.
disable-model-invocation: true
---

# Engflow PoC

## Purpose

Test a consequential technical premise with the smallest discriminating
experiment when execution is authorized.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md) within this Skill's scope.

- Follow the [shared experiment method](references/experiment-core.md): define
  the premise, discriminating observations, budget and permitted scope before
  running.
- Separate supporting, refuting and inconclusive evidence, and distinguish
  harness failures from premise refutation.
- Record commands, inputs, environment, relevant failed trials and side effects
  needed for reproducibility, keeping mutating runs single-writer.
- Return findings in conversation by default; write a durable report only on an
  explicit save request under the [record convention](references/records.md).

## Boundaries

Design, plan, read-only or report-save requests do not authorize running
probes. Temporary files needed for an authorized experiment do not grant
permission to edit production code, write unsolicited reports, invoke other
Skills or mutate Git/branch state.

## Completion

Report the observed results, premise verdict and confidence bounds, executed
commands, any retained paths or side effects, and what remains unverified for
production use.
