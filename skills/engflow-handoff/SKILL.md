---
name: engflow-handoff
description: "Transfer or resume essential context on explicit request, preserving decisions, source links, outstanding operations and authorization boundaries."
disable-model-invocation: true
---

# Engflow Handoff

## Purpose

Transfer or resume essential unpersisted session context without duplicating
accessible project records.

## Principles

- Capture the next objective, stopping point and read-first source links,
  preserving only context not already recorded in the repository.
- Keep settled decisions, open proposals, verified observations and pending
  approvals or source updates distinct.
- Record any live background operations (handle, scope, last observed status
  and uncertain side effects) and reconcile live repository state and
  permissions before acting on resume, following the
  [handoff method](references/method.md).

## Boundaries

Preparing, previewing or inspecting a handoff leaves project files and running
processes untouched (redact secrets and sensitive paths). On resume, execute
only the next requested and authorized step without invoking other Skills or
performing unauthorized commits/pushes.

## Completion

Return the handoff in conversation or save it to the authorized destination
(OS temporary storage by default, reporting the path and first safe action, or
falling back to conversation output if saving fails).
