---
name: engflow-specify
description: >
  Explain, explore or revise requirements, scope and observable acceptance.
disable-model-invocation: true
---

# Engflow Specify

## Purpose

Define what users and callers should experience. Start from an idea,
conversation or existing Spec.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md).
Check current behavior and counterexamples before accepting a claim.
[Delegate independent investigations](../engflow-research/references/delegation.md)
early when permitted. Use [deliberation](../engflow-common/references/decision-core.md)
for product choices and [specification changes](references/specification-core.md)
to revise behavior and acceptance together. Preserve IDs and exclude deferred
work from current acceptance.

## Boundaries

Explanation, exploration and corrections to understanding are read-only.
Follow [interaction guidance](references/interaction.md) for ambiguous intent.
Apply [persistence](../engflow-common/references/persistence.md) before writes.
Agreement alone grants no write. Even under maintenance, keep proposals in
conversation unless asked to record them as open.

Resolve [feature records](../engflow-common/references/feature-records.md)
before interpreting or updating a Spec. Apply the
[artifact contract](../engflow-common/references/artifact-contract.md) to previews and writes.
Change only authorized Spec content. Do not choose architecture, execute code
or invoke other Skills.

## Completion

Check coverage, consistency, edge cases, testability and scope. For substantial
Specs or substantive revisions, use
[independent validation and re-check](references/interaction.md#independent-validation-and-revision-re-check).
Claim independent review only on a returned review. Otherwise disclose
self-checks. Report saved paths, findings, open choices and pending approvals.
