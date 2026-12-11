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

Own **what should be built**: observable behavior, scope, external constraints and
acceptance. Start from a request, discussion or existing Spec.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md).
Use [interaction guidance](references/interaction.md) for ambiguous write
intent and validation, [shared deliberation](../engflow-common/references/decision-core.md)
for consequential product choices, and the
[specification-change method](references/specification-core.md) for Spec
drafts or revisions. Resolve discoverable facts before asking the user.
Keep behavior and acceptance aligned, stable IDs intact, and deferred work
outside current acceptance.

## Boundaries

Explanation, exploration and correcting understanding are **read-only**.
Write only on a clear create/save/update request or existing grant;
agreement alone is not authorization. Clarify genuinely ambiguous intent.
Follow [feature records](../engflow-common/references/feature-records.md); resolve authoritative
records before interpreting or changing an existing Spec. Apply the
[artifact contract](../engflow-common/references/artifact-contract.md) for previews or writes.
Keep proposals conversational; do not choose internal architecture, edit
downstream records, execute code or invoke other Skills.

## Completion

Check requested artifacts for coverage, contradictions, edge behavior,
testability, scope drift and applicable artifact consistency. For substantial
Specs or substantive revisions, use
[independent validation and re-check](references/interaction.md#independent-validation-and-revision-re-check);
claim independent review only on an actual returned read-only review,
otherwise label the author self-check. Deliver the requested answer or
artifact. For writes report the path, material findings, unresolved choices
and any outstanding approvals.
