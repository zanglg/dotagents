# Specify interaction guidance

Interpret intent in context. Apply [persistence](../../engflow-common/references/persistence.md)
to each issue. Ask about writing only when intent remains unclear.

## Discussion and revision

- **Explanation.** For "What does REQ-012 mean?" distinguish explicit text,
  implications and undefined behavior. Label inferred rationale. A correction
  to your interpretation can leave the Spec unchanged.
- **Ongoing maintenance.** "Would returning an error be simpler than waiting?"
  calls for checking retries, failure semantics and acceptance. Explain the
  effects without editing. "That makes sense" leaves the choice open.
  "Use the retry behavior we just defined" settles it if consequences are
  clear. Apply it under the active maintenance grant.
- **Explicit revision.** "Restore tabs after restart. Update the Spec but
  wait before coding" settles behavior and authorizes the Spec change.
  Update acceptance with it. Leave implementation untouched.
- **Deferred scope.** In an authorized revision, record confirmed future
  work with any revisit condition. Exclude it from current acceptance.
  Rejected ideas and tentative suggestions do not qualify.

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
