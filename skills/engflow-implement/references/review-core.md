# Implement code review method

Read-only code review method used both for standalone review requests and for
Implement's pre-completion review loop.

## Review target and evidence

Establish the requested target, baseline and actual source state first using
[scope guidance](scope.md). Pin available references to commit SHAs and state
included or excluded local work; never substitute a convenient snapshot, ignore
in-scope untracked files or treat stale test runs as current proof.

Read the diff alongside enough callers, consumers, tests and configuration to
judge real behavior and impact. Ground review in effective requirements and
binding contracts when present; missing optional Spec/Design/Plan files limit
requirement traceability without blocking a useful code review.

## Review priorities

Prioritize material defects introduced or exposed by the change:
- Functional correctness and observable requirement/contract coverage.
- Preservation of effective architectural responsibilities, state ownership,
  decision boundaries and invariants, even when public signatures and tests
  pass. Apply the
  [design contract method](../../engflow-design/references/design-core.md#preserve-architectural-guarantees);
  never flag departures from illustrative layouts or names unless an effective
  binding guarantee breaks.
- Maintainability: apply the shared [code-quality method](code-quality.md).
  Inspect cohesion, coupling, intent, ownership, duplication and unnecessary
  indirection. A concrete maintenance burden can be a defect even when tests
  pass and no current runtime failure is known.
- Failure paths, error handling, state transitions and data integrity.
- Resource lifecycle, cleanup, concurrency, races and idempotency.
- Security, trust boundaries, authorization and sensitive-data handling.
- API/schema compatibility, migration and downstream consumer impact.
- Consequential performance or operational regressions.
- Verification integrity and coverage: check whether existing validation covers
  claimed behavior, important failure and edge paths, and affected binding
  invariants, and whether tests exercise real behavior across changed
  boundaries rather than mocking away the logic under test. Treat weakened
  assertions, disabled checks, deleted invariants, swallowed errors or
  symptom-masking workarounds as concrete defects.

Honor a requested narrow focus. Treat code smells as investigation cues rather
than findings, omitting cosmetic nits, speculative abstractions and unrelated
pre-existing debt without concrete impact on the change.

## Finding threshold and classification

Every established finding requires source evidence and meaningful impact:
a concrete trigger, violated contract or demonstrated maintenance burden.
For maintainability, identify the affected responsibility or change path,
why the current structure increases the cost or risk of change, and a
proportionate remedy. Do not require an existing runtime failure; do not
infer a defect from a smell or metric alone. Check counterevidence and
existing guards first, and label pre-existing issues explicitly. Separate severity
(impact) from confidence (`high` or `medium` evidence strength); place
low-confidence concerns under open questions rather than findings.

| Severity | Meaning |
| --- | --- |
| P0 | Critical security compromise, catastrophic data loss/corruption or equivalent impact |
| P1 | High-impact security, availability, data-integrity or broad contract failure |
| P2 | Material but bounded functional, compatibility or maintainability defect |
| P3 | Narrowly scoped, lower-impact defect that remains concrete and worth fixing |

## Independent review and verification

For routine, low-risk changes where delegation is unavailable or
disproportionate, perform and disclose an honest self-review. For significant,
high-risk or broadly coupled changes, prefer a fresh-context independent
reviewer when supported.

Supply a neutral brief without seeding a preferred conclusion:
- **Target and baseline:** exact snapshot, commit/diff range and included
  files.
- **Effective contracts:** applicable requirements, accepted decisions and
  binding design guarantees (distinct from illustrative sketches).
- **Focus and constraints:** requested focus or defect lens, the shared code-quality method when applicable,
  and strict read-only limits.
- **Boundary rules:** inspect source and existing evidence only; do not edit
  files, run mutating builds/tests/probes or delegate further.

For high-risk multi-concern changes (such as combined concurrency, security and
compatibility edits), split independent reviewers by distinct defect perspective
when justified, and verify consequential findings against source yourself.

Claim independent review only when a separate read-only reviewer was actually
dispatched and returned a review result; failed dispatches, timeouts or missing
responses count only as self-review if the caller inspected the code directly.
During implementation, fix substantiated in-scope findings, including
maintainability defects, autonomously, rerun affected checks and re-review
material edits; escalate only findings that
require changing requirements, binding contracts or authority.

## Delivery

For each finding, state severity, confidence, `file:line` location, triggering
condition, violated contract or maintenance burden, concrete impact and
minimal fix direction.
Consolidate duplicates sharing a root cause. Scale the summary to the scope:
report the inspected snapshot, evidence checked, review mode (independent or
self-review), prioritized findings and any genuine coverage limits.
