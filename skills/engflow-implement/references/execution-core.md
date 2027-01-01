# Implementation

Check repository conventions against live callers, contracts and tests.
Apply the [code-quality method](code-quality.md) within the affected scope.

## Root-cause debugging

Capture a minimal reproduction or concrete observation before editing.
Isolate the violated invariant, fix its cause and check the original trigger.
Reject symptom masking such as arbitrary sleeps or swallowed errors.

## Failure circuit breaker

After two consecutive fixes for the same failure without narrowing its
cause, stop patching. Isolate your speculative edits. Recheck the inputs,
contract and actual path using [source evidence](../../engflow-research/references/research-core.md)
or an [authorized experiment](../../engflow-poc/references/experiment-core.md).
Resume fixes only when new evidence supports a testable explanation.
Escalate consequential requirement or design gaps with evidence, attempts
and options. Continue independent work.

## Verification integrity

Exercise real behavior across the changed boundary, including failures
and binding invariants. Mocked collaborators cannot prove integration.
Never weaken assertions, remove invariants, skip failures or relax acceptance
to pass checks. Run targeted checks as you iterate and verify the integrated result.

At milestones, compare the actual diff with requirements and
[binding guarantees](../../engflow-design/references/design-core.md#preserve-architectural-guarantees).
Serialize writes in a shared checkout. Helpers stay read-only. Separately
authorized isolated workers need disjoint ownership, explicit interfaces
and integrated verification by the lead.
