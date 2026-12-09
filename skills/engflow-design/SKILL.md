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

Own **how the solution should work**: architecture, binding technical
contracts and rationale. Start from sufficient direct input or existing records.

## Principles

Follow the [engineering principles](../engflow-specify/references/principles.md).
Ground the simplest sufficient solution in effective requirements and live code.
Use [shared deliberation](../engflow-specify/references/decision-core.md)
for consequential architecture or public contract choices, including reopened
decisions. Settle routine details autonomously. Preference does not prove
feasibility.
Load the [design method](references/design-core.md) for non-trivial
tradeoffs, reopened decisions, binding guarantees, material feasibility gaps
or failure/migration boundaries. For material structural uncertainty,
[reason through an evolving skeleton](references/design-core.md#reason-through-an-evolving-skeleton)
to expose critical-path conflicts and test consequential premises early.
Use [evidence guidance](references/investigation.md) for material source or
runtime gaps. When feasibility or drift warrants it, provide a concise
blueprint and [trace architectural guarantees](references/design-core.md#preserve-architectural-guarantees)
across ownership, responsibilities and invariants. Distinguish binding,
illustrative and proposed details.

## Boundaries

Follow [feature records](../engflow-specify/references/feature-records.md)
for selection, paths and ownership. Apply the
[artifact contract](../engflow-specify/references/artifact-contract.md) for previews or writes.
Keep previews conversational; write only authorized Design material.
Do not invent requirements, assign tasks, edit production code, run
unauthorized experiments or invoke other Skills.

## Completion

Check applicable artifact consistency before returning previews or completing
writes. Deliver the solution, rationale, tradeoffs, verification focus and
material risks; report saved path and affected downstream records if applicable.
