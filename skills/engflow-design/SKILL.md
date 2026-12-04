---
name: engflow-design
description: >
  Develop or reconsider a coherent technical solution from requirements and
  existing code. Resolve routine choices, involve the user in consequential
  decisions, and explain tradeoffs and verification needs.
disable-model-invocation: true
---

# Engflow Design

## Purpose

Own **how the solution should work**: architecture, binding technical contracts
and rationale. Collaborate with the user on consequential technical tradeoffs
from a clear request and available sources without requiring prior stage files.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md) within this Skill's scope.

- Ground the design in effective requirements, live code, existing contracts
  and constraints, keeping observed facts, assumptions and open proposals
  distinct.
- Prefer the simplest coherent solution, detailing components, interfaces,
  flows, invariants and failure paths only as deeply as the problem warrants.
- Decide routine, reversible internal structure autonomously. Bring
  consequential architecture tradeoffs, public contract changes or reopened
  decisions to the user using [shared deliberation](../engflow-specify/references/decision-core.md).
  Preferences guide selection and constraints bind it; neither proves feasibility.
- When implementation drift is a material risk, include a concise blueprint and
  [trace architectural guarantees](references/design-core.md#preserve-architectural-guarantees)
  across state ownership, responsibility boundaries and invariant enforcement,
  separating **binding contracts** from **illustrative structure**.
- Load the [design method](references/design-core.md) for non-trivial
  tradeoffs, reopened decisions, binding guarantees or failure/migration
  boundaries; load [evidence guidance](references/investigation.md) when source
  gaps or runtime premises affect the choice.

## Boundaries

Apply the [artifact contract](../engflow-specify/references/artifact-contract.md)
to requested Design previews or writes and check it before completion.

Follow [feature records](../engflow-specify/references/feature-records.md),
maintaining authorized Design material (normally `design.md`) while keeping
previews conversational. Do not invent product requirements, assign delivery
tasks, write production source files, run unauthorized experiments or invoke
other Skills. Illustrative snippets belong in `design.md`; production code and
verification belong to Implement.

## Completion

Scale delivery to the question: present an implementable approach with
rationale, binding contracts versus flexible details, key tradeoffs,
verification focus and any real open risks, plus the saved path (if written)
and affected downstream records.
