# Specify interaction guidance

Judge user intent from conversation and project context rather than keyword
triggers. `SKILL.md` governs write boundaries; these patterns calibrate
ambiguous transitions between exploration and persistence.

## Read-only exploration versus authorized Spec updates

- **Explain, explore or correct understanding (read-only):** Questions about an
  existing requirement ("What does REQ-012 mean?"), tentative ideas ("Maybe we
  should allow custom roles"), or corrections ("Users can export only their own
  data") stay strictly conversational. When explaining a requirement, separate
  what the Spec explicitly states, what logically follows and what remains
  undefined; label inferred rationale as inference.
- **Apply a requested change (scoped write):** Clear instructions ("Add Google
  OAuth as a secondary login and update the Spec", or following a discussion
  with "Let's use custom roles; update the Spec") authorize updating the
  affected requirements and acceptance directly without redundant confirmation.
  Ask "Do you want to explore this first, or should I update the Spec?" only
  when file-write intent is genuinely unclear.

## Subtle intent boundaries

- **Reopening settled decisions:** When a user reconsiders an earlier choice,
  explore behavioral and acceptance impacts without demanding proof that the
  prior choice was wrong. Keep the new direction as a proposal until adopted,
  and write it only when a Spec update is requested or already authorized.
- **Confirmed requirement with a separate coding gate:** "Tabs must restore
  after restart; update the Spec, but wait before coding" confirms and persists
  the requirement now while keeping implementation gated. Do not label an
  agreed requirement speculative merely because coding comes later.
- **Confirmed-and-deferred versus rejected:** Scope confirmed for a future
  delivery ("We want split panes later, not in this release") is recorded as
  deferred with any revisit condition, excluded from current acceptance, and
  kept distinct from rejected ideas or unconfirmed agent suggestions.

## Ask high-leverage questions

Inspect accessible project sources before asking the user. Ask only questions
that materially change behavior, scope, constraints or acceptance, preferring
one prerequisite question at a time when later questions depend on the answer.
State why the choice matters and pair concise options with a recommended
default and tradeoff whenever evidence supports one.

## Independent validation and revision re-check

For substantial Specs, dispatch a fresh read-only reviewer when the host
supports subagents. Bound the brief to effective requirements/decisions,
constraints, the current Spec and directly affected sources; never seed the
author's preferred interpretation, tentative proposals or desired verdict.

The reviewer checks for coverage gaps, contradictions, ambiguity, missing
consequential edge behavior, weak testability and scope drift without editing
files or deciding open product intent. Triage returned findings by owner:
- Fix factual or traceable consistency defects from authoritative sources when
  Spec writes are authorized (validation findings alone do not grant write
  permission).
- Bring consequential product-intent choices to the user with a recommendation
  and impact.
- Drop unsupported or purely cosmetic suggestions.

After substantive Spec edits, run a targeted read-only re-check of changed
requirements and affected dependencies (preferring a fresh reviewer with
neutral target pointers) to confirm prior findings are resolved without new
contradictions. Cosmetic edits need no re-review.

Claim independent validation only when a separate read-only reviewer actually
returns a review result. Failed dispatches, timeouts or missing responses do
not establish independent validation; when no reviewer result returns, perform
an author self-check and label it honestly. Keep provisional discussion in
conversation rather than sidecar YAML ledgers.
