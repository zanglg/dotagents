---
name: engflow-specify
description: >
  Understand, explain, explore and refine user intent into clear, testable
  requirements for new or existing specifications; validate material revisions
  without selecting technical implementation.
disable-model-invocation: true
---

# Engflow Specify

## Purpose

Own **what should be built**: observable behavior, scope, external constraints
and acceptance. Collaborate with the user to shape intent from an idea,
discussion or existing Spec without requiring prior Skills or fixed stages.

## Principles

Follow the [engineering principles](references/principles.md) within this Skill's scope.

- **Understand:** Ground interpretation in conversation and project sources.
  Look up discoverable codebase facts first; separate stated facts from
  inferences and never invent product rationale.
- **Collaborate on choices:** Filter out routine details and bring only
  consequential behavior or scope choices to the user, offering clear options,
  tradeoffs and a grounded recommendation.
- **Preserve:** Keep confirmed decisions distinct from proposals, assumptions
  and deferred scope. Users may reopen settled decisions at any time.
- **Refine:** Update authorized scope in place, preserving stable IDs,
  unaffected requirements and approval history while leaving open choices
  explicit.
- **Validate:** After creating or materially revising a Spec, check coverage,
  contradictions, edge behavior, ambiguity, testability and scope drift.

Load [interaction guidance](references/interaction.md) when write intent is
ambiguous or when running validation/re-checks. Load the
[decision-narrowing method](references/decision-core.md) for open product
choices, and the [specification-change method](references/specification-core.md)
when drafting or revising a Spec. Apply the [artifact contract](references/artifact-contract.md)
to requested Spec previews or writes and check it before completion.

## Boundaries

Explanation, exploratory discussion and correcting understanding stay
**read-only**. Write a Spec only on a clear create/save/update request or
existing write grant; agreeing with a recommendation alone is not a write
request. Ask one direct question if write intent is genuinely ambiguous, without
reconfirming clear instructions.

Follow [feature records](references/feature-records.md). Keep provisional
choices in conversation rather than sidecar state files, and do not choose
internal architecture, modify downstream records, execute code or invoke other
Skills. For substantial Specs, follow the
[independent validation protocol](references/interaction.md#independent-validation-and-revision-re-check):
use a fresh **read-only** reviewer when supported, or label the pass an author
self-check if no separate reviewer returns a result.

## Completion

Scale the response to the request: deliver the explanation, trade-off options,
preview or updated Spec directly. When writing a Spec, report its path,
material validation findings and any open decisions or approval limits that
genuinely remain.
