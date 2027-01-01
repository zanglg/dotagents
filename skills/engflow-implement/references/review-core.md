# Code review

Inspect read-only. Establish [scope](scope.md), baseline, commit SHAs and
included local changes, including untracked files. Review the actual diff
with relevant callers, tests and configuration. Missing optional records
limit traceability. Stale results cannot prove current behavior.

## Findings

Honor the requested focus. Prioritize defects introduced or exposed by
the change. Check behavior, failure recovery, concurrency, resource lifetimes,
security, compatibility, migration, performance and operational impact.
Leave unrelated debt and cosmetic preferences out of findings.

Trace [architectural guarantees](../../engflow-design/references/design-core.md#preserve-architectural-guarantees)
through state ownership, responsibilities and invariants even when tests
pass. Apply [code quality](code-quality.md) to demonstrated maintenance costs.
Check verification integrity. Look for weakened assertions, disabled checks,
masked failures and mocks that bypass changed behavior.

Check guards and counterevidence. Separate pre-existing issues from new
defects. Rate severity by impact and confidence by evidence strength
(high or medium). Leave low-confidence concerns as open questions.

| Severity | Meaning |
| --- | --- |
| P0 | Critical security compromise, catastrophic data loss/corruption or equivalent impact |
| P1 | High-impact security, availability, data-integrity or broad contract failure |
| P2 | Material but bounded functional, compatibility or maintainability defect |
| P3 | Narrowly scoped, lower-impact defect that remains concrete and worth fixing |

## Independent review

Prefer fresh independent review for significant or high-risk changes when
supported. Give a neutral brief covering target and baseline, exact files,
binding contracts, focus and [quality criteria](code-quality.md). Reviewers
inspect sources and existing evidence only. No edits, mutating checks or
further delegation. Split by defect perspective when distinct risks justify
it. Verify consequential findings at source.

Claim independent review only after a separate reviewer returns a result.
If unavailable or disproportionate, inspect directly and disclose self-review.
A timeout supplies no review.

## Delivery

Group findings by root cause. Give severity, confidence, file and line,
trigger or maintenance burden, impact and minimal remedy. Report snapshot,
review mode, evidence and coverage limits. Standalone review ends here.
During implementation, fix substantiated in-scope defects, recheck and
review material edits again. Escalate changes to contracts or authority.
