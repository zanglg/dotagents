# Implementation execution craft

Apply this method within Implement when calibrating to an unfamiliar area,
debugging non-trivial failures, designing verification checks, or recovering
from stalled fixes.

## Calibrate to repository conventions

Before editing an unfamiliar module, extract the repository's live contracts:
module dependency direction, state ownership idioms, error-handling and
logging conventions, configuration boundaries, and how tests exercise real
behavior. Follow established local patterns unless an effective requirement
or design decision requires a change. Do not introduce parallel abstractions
or foreign conventions when existing ones fit. Apply the shared
[code-quality method](code-quality.md) while choosing and refining the changed
structure; local precedent is not a reason to reproduce avoidable debt.

## Root-cause debugging

For non-trivial failures, bugs or unexpected test behavior:

1. **Reproduce first:** Capture the smallest reliable failing check or
   concrete observation on the actual target state before editing.
2. **Isolate the cause:** Form falsifiable hypotheses and narrow the failing
   boundary through source inspection, targeted tracing or bisection.
3. **Fix cause, not symptom:** Repair the underlying invariant, state
   transition or contract mismatch, then add a focused regression check
   covering the exact triggering condition.

Do not mask failures with swallowed errors, silent fallbacks, arbitrary
sleeps, broadened permissions or loosened types unless an effective contract
explicitly requires that behavior.

## Failure circuit breaker

If two consecutive fix attempts on the same failure do not narrow the root
cause, **stop patching**. Do not layer workaround upon workaround.

- Discard or isolate speculative edits that did not help.
- Re-read the failing contract, inputs and actual code path from scratch.
- Check whether a premise about the runtime, existing code or design
  guarantee is wrong; use the
  [shared research method](../../engflow-research/references/research-core.md)
  or authorized
  [experiment method](../../engflow-poc/references/experiment-core.md) to
  resolve the gap.
- If the failure exposes a consequential design or requirement gap, pause
  dependent work and escalate with evidence, attempts and options.

Resume patching within existing authority only when new evidence narrows the
failing boundary and supports a falsifiable fix hypothesis. Otherwise continue
investigation or report the unresolved blocker.

Never weaken assertions, delete invariants, skip failing tests or relax
acceptance criteria to make checks pass.

## Verification integrity

Design checks that exercise real behavior across the changed boundary:

- Avoid tautological tests that mock away the logic under test and only
  assert mock call wiring.
- Cover normal behavior, important failure/edge paths and affected binding
  invariants.
- Distinguish unit isolation from integration evidence; a unit check with
  stubbed collaborators does not prove end-to-end wiring or contract
  compatibility.
- Run targeted checks while iterating, then run proportionate integration
  and regression checks on the final integrated state.

## Context hygiene and parallel boundaries

During long or multi-milestone implementations, re-anchor at milestone
boundaries against effective requirements,
[binding design guarantees](../../engflow-design/references/design-core.md#preserve-architectural-guarantees)
and actual `git diff` rather than relying on stale conversation memory.

Keep writes serial in a shared checkout; helpers remain read-only. If the
host separately authorizes isolated parallel workers (for example, disjoint
worktrees with non-overlapping file ownership), define explicit interface
boundaries up front and verify the integrated result in the parent before
reporting completion.
