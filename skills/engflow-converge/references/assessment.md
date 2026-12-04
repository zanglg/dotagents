# Convergence assessment method

Evaluate cross-artifact consistency and evidence freshness within Converge's
read-only scope.

## Authority and evidence freshness

Resolve effective authority from available records in precedence order without
requiring optional documents:
1. User-approved requirements, decisions and constraints (`spec.md` or request).
2. Accepted technical decisions and binding contracts (`design.md`).
3. Current delivery milestones (`plan.md`) and optional task records (`tasks.md`
   or inline tasks; milestone-only plans or direct Spec implementations are valid).
4. Actual source code, configuration, tests and public interfaces.
5. Recorded validation outputs.

Proposals or stale notes never override accepted decisions; when two effective
sources conflict or authority is genuinely ambiguous, classify affected scope
as `BLOCKED`.

Judge validation evidence by the exact source snapshot and behavior it
exercised rather than surface status indicators:
- Match recorded runs to a commit SHA or verified working-tree state, command
  and environment; `HEAD` test results do not cover later working-tree edits.
- Never treat planned checks, task checkboxes or a clean `git status` as proof
  of behavioral coverage.

## Semantic and identity alignment

Use the [artifact contract](../../engflow-specify/references/artifact-contract.md)
and its terminology reference to assess applicable records. Identify actual
concept aliases or changed meanings, identity collisions or drift, unresolved
references, and open decisions treated as effective contracts. Distinguish
legacy/project conventions from genuine inconsistencies. Flag structural
nonconformance only where the contract applies and proportion severity to
engineering impact; do not classify harmless prose variation as a defect.
This assessment is optional and read-only, not a prerequisite for local checks.

## Assessment steps

1. **Scope and authority:** Fix the feature target, revision, included local
   changes and exclusions; separate accepted, proposed, deferred and open items.
2. **Trace coverage:** Map material in-scope requirements across applicable
   contracts, milestones/tasks (when present), code paths and tests without
   demanding artificial matrices or missing optional stage files.
3. **Audit consistency and evidence:** Flag contradictions, stale technical
   premises, broken dependencies, unverified claims or stale test runs without
   executing checks yourself.
4. **Assign owners:** Group findings into confirmed gaps, authority blockers and
   coverage limits, naming the artifact or activity that owns each fix.

## Status precedence

Select one primary status by whether a trustworthy delivery conclusion holds:

1. **`BLOCKED`:** Unresolved authority conflict or missing/stale required
   validation evidence (such as a required PASS tied to an older Git revision
   or a plan contradicting an approved constraint). Report coexisting concrete
   gaps alongside the primary `BLOCKED` status.
2. **`GAPS_FOUND`:** Clear authority and current evidence reveal remediable
   requirement, contract, implementation or test coverage omissions.
3. **`PARTIAL`:** Bounded assessment where a full baseline was neither
   requested nor required, with no known critical blockers or material defects
   hidden inside it.
4. **`CONVERGED`:** All applicable in-scope requirements, contracts and
   required current evidence align (including simple Specs implemented directly
   with current verification). Disclose remaining scope or access limits.
