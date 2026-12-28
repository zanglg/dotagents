---
name: engflow-handoff
description: >
  Transfer or resume session context, including live operations and pending decisions.
disable-model-invocation: true
---

# Engflow Handoff

## Purpose

Preserve what the next session cannot recover from project records.

## Principles

Follow the [engineering principles](../engflow-common/references/principles.md)
and [handoff method](references/method.md). Give the objective, stopping point
and source links. Preserve [terminology and IDs](../engflow-common/references/terminology.md).
Distinguish decisions, proposals, observations, pending updates and approvals.
Identify live operations, handles, scope, last known status and possible effects.

## Boundaries

Leave project files and processes untouched during preparation or preview.
Redact secrets and sensitive paths. On resume, reconcile live state and
permissions before taking the next authorized step. Do not invoke other Skills
or commit or push without authorization.

## Completion

Return the handoff in conversation. On an explicit save request, use the
authorized destination or OS temporary storage by default. Report the path
and first safe action. Fall back to conversation if saving fails.
