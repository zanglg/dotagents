# Technical design method

Turn effective requirements and live codebase knowledge into a coherent
technical solution. Use judgment; apply only the sections that fit the task.

## Understand the problem

Inspect the request, effective requirements, live code and existing records.
Extract the repository's active architectural conventions (dependency
direction, state ownership idioms, error and test contracts) before proposing
new abstractions. Separate required behavior from user preferences, codebase
facts and assumptions, asking only when an open choice materially alters the
architecture.

## Choose the right depth

Start with the simplest design that fits the system. Deepen only where
uncertainty or blast radius warrants it -- such as data models, concurrency,
consistency boundaries, recovery, performance tradeoffs or compatibility
contracts. Focused deep dives can revise one subsystem without rewriting the
entire design.

Settle routine, reversible details autonomously. Use [shared deliberation](../../engflow-specify/references/decision-core.md)
for consequential choices; investigate discoverable evidence gaps first. When the user supplies a technical preference or reopens a
sound settled design, evaluate feasibility and downstream impact honestly:
preferences guide choices and explicit constraints bind them, but neither
establishes feasibility. Keep the prior decision in force while an alternative
is only under discussion; once the user adopts a replacement, update the
authorized design directly without redundant confirmation loops.

## Close calls

**Who can settle the question?** Consider two changes to a lookup. If ordering
and freshness are already specified, Design can pick an internal index from
access patterns and project conventions -- checking callers that rely on
ordering before choosing a hash map, and marking the index illustrative so
Implement knows what may vary. Now suppose caching could return stale reads: if
the contract requires immediate visibility, stale reads are ruled out; if
freshness is open and user-visible, explain the latency-versus-staleness
tradeoff and let the user decide. Benchmarks measure latency; only the
requirements owner settles acceptable staleness.

**What changes when a decision is reopened?** Suppose a user prefers
asynchronous delivery after agreeing to a synchronous call. Trace callers that
rely on immediate completion and explain the impact on acknowledgement, retries
and observable success. Once the user adopts the change, update the affected
design decisions and flag impacted acceptance or delivery milestones while
preserving unaffected contracts.

## Use structure only when it helps

Maintain a single feature-level `design.md`, using focused Topic subsections
only for questions with real alternatives or consequences. Add an optional
implementation blueprint (conceptual route, structural boundaries or brief
interface/type skeletons) only when it prevents material implementation drift,
without prescribing routine file or class layouts.

## Preserve architectural guarantees

Trace state ownership, responsibility for consequential decisions, and where
binding invariants are enforced across normal, failure and recovery paths.
Classify elements explicitly:

- **Effective binding guarantees:** accepted contracts, state ownership,
  responsibility boundaries and invariants that implementation must preserve.
  Routine agent choices within delegated scope can also bind downstream code.
- **Illustrative details:** example class names, file layouts and pseudocode
  that Implement may adapt freely while preserving binding guarantees.
- **Open proposals:** unaccepted alternatives or assumptions that must not
  silently become implementation obligations.

For example, if Design binds atomic per-stream sequence allocation to the event
log on append, moving allocation into independent producers breaks that
architectural guarantee even if public method signatures and unit tests still
pass. Conversely, swapping an illustrative internal lookup index needs no
Design change when ownership, ordering, freshness and invariants still hold.

## Failure modes, evolution and retirement

When touching stateful workflows, public interfaces or persistent data, design
beyond the happy path:

- **Failure and blast radius:** Trace partial failures, timeouts, retries,
  idempotency and recovery across affected boundaries so invariants hold under
  faults.
- **Compatibility and evolution:** Define safe transitions for existing
  callers, stored data or wire formats (backward compatibility, dual-read/write
  or explicit migration stages).
- **Retirement and complexity budget:** Name superseded paths, shims or legacy
  branches to delete after cutover rather than leaving transitional layers
  permanently beside new ones.

## Evidence and readiness

Use the [shared research method](../../engflow-research/references/research-core.md)
for consequential source-evidence gaps, and [evidence guidance](investigation.md)
when a runtime question needs an authorized probe. Design is ready when
Implement can proceed without rediscovering core architecture or binding
contracts; state material assumptions, verification needs and open risks
concisely.
