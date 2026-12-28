# Choosing a verdict and recommendation

Judge the requested scope using the strongest applicable evidence.

| Verdict | Evidence needed |
| --- | --- |
| `FEASIBLE` | At least one supported path satisfies all hard constraints together. |
| `CONDITIONALLY_FEASIBLE` | A supported path works under a specific, selectable prerequisite allowed by the request. State who can ensure it and what happens without it. |
| `INFEASIBLE` | A contradiction or demonstrated limit excludes every permitted path. State why alternatives cannot avoid it. |
| `INCONCLUSIVE` | A decisive fact remains unknown, evidence conflicts, or the search ended without establishing a path or ruling out alternatives. |

A condition must have evidence behind it. "If performance is good enough"
leaves a required performance threshold unresolved. A condition that violates
a hard requirement belongs in a separate rescope proposal.

Choose an action independently. Recommend `PROCEED` when evidence and costs
support further work, `VALIDATE` for a decision-changing check, `RESCOPE`
when changing a constraint would help, `DEFER` when timing, cost or missing
dependencies favor waiting, or `STOP` when further pursuit lacks a credible
payoff. Explain the basis and leave commitment to the user.

## Calibration

- A documented atomic operation exists only on tier B. The deployment owner
  can select either tier. If the operation suffices, report
  `CONDITIONALLY_FEASIBLE` with tier B required. If both tiers must work and
  tier A forbids every way to provide the guarantee, report `INFEASIBLE`.
- A cache passes a latency test with stale reads. A direct read meets the
  freshness requirement but has no latency evidence. With both guarantees
  required, report `INCONCLUSIVE` and test direct reads at target load when
  authorized. Combining the two results would overstate coverage.
- A supported migration meets all hard limits. Its measured cost exceeds the
  user's expected benefit this quarter. `FEASIBLE` with `DEFER` is coherent.
