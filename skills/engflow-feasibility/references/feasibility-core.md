# Assessing a feature

## Define success

Recover the observable outcome, target versions and operating conditions from
the request and authoritative records. Separate mandatory guarantees and
budgets from preferences and assumptions. Check accessible facts first.
If a choice changes feasibility, use [deliberation](../../engflow-common/references/decision-core.md)
to surface the decision or give scoped alternatives. Preserve the original
question even when proposing a narrower one.

Work backward from success to identify conditions every permitted path
must meet. Where decisive, derive bounds from capacity, timing or resource
lifetimes. Trace each limit to its source and ask whether changing the
mechanism removes it. Meeting a necessary bound alone cannot prove feasibility.

## Investigate until the decision is supported

Use [source investigation](../../engflow-research/references/research-core.md)
to establish current behavior, platform guarantees and counterexamples.
Distinguish a missing implementation from a fundamental limit. Cite the
relevant revision, source locations, specifications or observations.

Follow new leads yourself within the requested scope. For example, to check
hardware support, identify the deployed revision, compare its specification
with driver paths and active configuration, check caller access and look for
observations on that target. Report each layer separately where they differ.
An available API alone cannot establish that the device supports the feature.

Follow leads that could change the answer until the evidence, authority or
budget runs out. For unresolved blockers, identify what you checked, which
paths depend on the gap and the smallest input needed to proceed. Continue
independent inquiries.

## Compare routes

For structural uncertainty, borrow the [Design skeleton](../../engflow-design/references/design-core.md#reason-through-an-evolving-skeleton)
to walk a plausible route through success, failure and recovery. Trace where
each hard guarantee would be enforced. Explore materially different routes
when they could avoid a blocker or change the recommendation. Stop at the
detail needed to judge feasibility. A contradiction common to every allowed
route can settle the question early.

## Test the deciding premises

For each premise that could change the answer, connect the dependent routes,
supporting and conflicting evidence, and the consequence of failure. Check
shared blockers early. Prefer a cheap observation that separates competing
explanations. Distinguish a proposed mechanism from observed behavior.

When runtime evidence matters, describe the inputs, environment and outcomes
that distinguish success from failure. With explicit execution authority,
use the [bounded experiment method](../../engflow-poc/references/experiment-core.md)
within the permitted budget. Run decision-relevant checks under that grant
without requesting separate PoC invocations. Without authority, report the
gap and continue with independent evidence. A broken harness leaves the
premise unresolved.

On receiving results, check their revision, workload and scope. Revisit every
dependent route, including alternatives sharing the premise. Recheck whether
the surviving guarantees hold **together** under the same conditions. Explain
what changed from the previous assessment and why. Preserve unrelated findings.

## Weigh the cost

Compare viable paths against the current baseline. Consider relevant changes
to interfaces, compatibility, migration, performance, reliability, verification
and ongoing ownership. Ground estimates in affected components or measurements.
Flag missing cost or benefit data when it limits the recommendation. Never
average away a hard constraint or invent an investment threshold.
