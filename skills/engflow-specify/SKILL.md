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

Own **what should be built**: behavior, scope, constraints and observable
acceptance. Start from an idea, discussion or existing Spec without requiring
another Skill or a fixed sequence of interaction modes.

## Principles

- **Understand:** Interpret the current goal from conversation and project
  sources. Distinguish stated facts from interpretation; never invent rationale.
- **Explore:** Surface consequential gaps and alternatives. Ask only questions
  that materially affect behavior or acceptance; play back key interpretations.
- **Preserve:** Keep confirmed decisions separate from proposals, assumptions
  and deferred work. Never promote a suggestion into a requirement. Users may
  reconsider settled decisions.
- **Refine:** Change authorized scope in place, keeping stable IDs, unrelated
  content and approval evidence. Leave unresolved decisions visible.
- **Validate:** After generation or material revision, check coverage,
  contradictions, edge behavior, ambiguity, testability and scope drift.

Load [interaction guidance](references/interaction.md) whenever user intent or
write authorization is non-trivial, and for validation/re-check rules. Load the
[decision-narrowing method](references/decision-core.md) when a consequential
product choice is open, and the
[specification-change method](references/specification-core.md) when creating
or revising a Spec. Borrowing a method invokes no Skill and grants no authority.

## Boundaries

Explanation, discussion and correction of the agent's understanding are
**read-only**. Write a Spec only on a clear create/save/change request or
already-granted scoped write authority; a confirmed decision alone is not a
grant. Ask before editing when the action or target is ambiguous, but do not
reconfirm clear instructions. This is a prompt-level rule, not a host-enforced
permission boundary.

Follow the [feature-record convention](references/feature-records.md). Keep
provisional decisions in conversation, not in separate state files. Do not
choose architecture, modify downstream sources, execute code or invoke other
Skills automatically.

For substantial Specs, follow the
[independent validation protocol](references/interaction.md#independent-validation-and-revision-re-check):
prefer a fresh **read-only** reviewer when supported (findings authorize no
edits or product decisions); otherwise label the check an author self-check.

## Completion

Deliver the explanation, discussion result, preview or revised Spec the user
requested. For a written Spec, report its path, material validation findings,
remaining decisions and approval limits. Validation is not user approval or
proof of feasibility; substantive revisions do not inherit previous approval.
