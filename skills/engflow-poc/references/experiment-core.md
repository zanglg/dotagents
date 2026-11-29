# Shared bounded-experiment method

Apply this method to test a concrete technical premise with the smallest
discriminating runtime probe when execution is authorized.

## Permission and safety

Confirm permitted commands, writes, side effects and budget before running.
Reuse existing execution authority without per-probe prompts, but never treat a
design-only, plan-only, read-only or report-save request as permission to execute
code. Temporary directories do not isolate network, process or live-system side
effects.

## Experiment quality

State the premise and what observation supports or refutes it before running.
Exercise the actual mechanism with minimal setup rather than building a partial
feature. Separate harness failures from premise refutation, and treat a passing
probe as evidence only for the conditions actually exercised. Record commands,
inputs, environment, relevant failed trials and observed outputs accurately.

## Single-writer and cleanup discipline

Keep mutating probes in the active agent by default; any delegated worker
starts and resumes read-only unless given a fresh, exclusive write grant (which
expires on pause or return, with no recursive delegation or competing writers).
Stop once evidence is sufficient, budget is spent or a hard blocker appears;
retry only with a revised hypothesis. Quiesce spawned processes, check uncertain
side effects before retrying timed-out runs, and clean up only experiment-owned
artifacts while preserving user work.
