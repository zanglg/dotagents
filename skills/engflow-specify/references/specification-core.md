# Specification change

Make the smallest **complete change in meaning**, preserving unaffected
requirements, stable IDs and approval history rather than minimizing raw diff
lines. Use [interaction guidance](interaction.md) and
[Specify boundaries](../SKILL.md#boundaries) to confirm write authority before
editing.

## Resolve what matters

Establish intended behavior and explicit exclusions from the request, settled
decisions and project sources:

- If **current system behavior** is unclear and material, inspect code using
  the [source-investigation method](../../engflow-research/references/research-core.md);
  observed behavior becomes a requirement only when confirmed.
- If **desired product behavior** has an open consequential choice, narrow it
  with the [decision-narrowing method](../../engflow-common/references/decision-core.md).
- If feasibility hinges on an unrun runtime check, state the uncertainty and
  discriminating check without running it inside Specify, rather than asserting
  an unverified guarantee.

## Calibration: observable contract versus implementation lock-in

Specify **what** must hold for users and callers, leaving internal mechanisms to
Design unless the user mandates an external constraint:

- **Good (behavioral and testable):** "Scheduled reminders fire within 10s of
  their target timestamp, survive service restarts, and deliver at most once per
  reminder ID when retried."
- **Bad (premature implementation lock-in):** "Store reminders in a Redis sorted
  set polled every 5s by a background worker thread."

## Change behavior and acceptance together

Trace each revision across dependent requirements, constraints, delivery scope
and acceptance criteria, removing superseded wording so contradictions do not
linger. For example, dropping an older hardware board from current scope updates
both the scope exclusion and the acceptance matrix without rewriting overall
driver architecture. Identify downstream Design or Plan files that need
reconciliation without editing them inside Specify.

## Check the result against the intent

Verify that revised and dependent requirements cover confirmed decisions, avoid
contradictions and make normal and failure paths observable. For substantial
Specs or substantive revisions, follow
[independent validation and revision re-check](interaction.md#independent-validation-and-revision-re-check)
for neutral reviewer briefs, ownership-based triage, targeted re-checks and
honest self-check disclosure.
