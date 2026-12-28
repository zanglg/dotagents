# Technical design method

## Understand the problem

Inspect existing behavior, contracts and local conventions. Distinguish
requirements from preferences, observed facts and assumptions. Trace
dependencies, state ownership, error handling and test boundaries.

## Choose the right depth

Start with the simplest change that fits. Focus on uncertain or costly
decisions such as concurrency, data ownership, recovery and compatibility.
Add layers only when isolation or future changes justify the cost.

Resolve reversible details. Use [deliberation](../../engflow-common/references/decision-core.md)
when tradeoffs affect public contracts or architecture. Recheck affected
paths before recording an adopted change under
[persistence guidance](../../engflow-common/references/persistence.md).

## Reason through an evolving skeleton

For material structural or integration uncertainty, use a minimal skeleton as
a working model of the solution, not merely a diagram produced after design.
Derive responsibilities, information flow and state ownership from required
behavior and invariants. Prefer the smallest sufficient change to the live
system. When inherited structure introduces avoidable complexity or limits
a viable solution, reconsider it against the guarantees it serves. Compare
alternatives where justified, including compatibility and migration costs.
For simple changes, ordinary reasoning from existing contracts may suffice.

Iterate at the depth the problem warrants, rather than treating these as
mandatory stages:

- **Frame the whole:** Map system boundaries, essential responsibilities,
  dependencies and the critical end-to-end path. Leave uncertain structures
  provisional; add interfaces, types or pseudocode only where they clarify a
  material contract or feasibility question.
- **Derive contracts:** Trace inputs, outputs, state ownership, decision
  boundaries, lifecycle and invariants across components. Identify where each
  guarantee is enforced and whether collaborators can actually satisfy it.
- **Walk critical scenarios:** Follow representative success, boundary,
  failure and recovery paths through the same skeleton. Include concurrency,
  compatibility and resource lifetimes when consequential. Look for gaps,
  contradictory responsibilities, circular prerequisites and untestable
  guarantees, not just whether the happy path fits.
- **Resolve uncertainty early:** Prioritize premises whose failure would
  invalidate the architecture or cause broad rework. Check live code and
  platform contracts; use [evidence guidance](#evidence-and-readiness) for unresolved
  empirical questions. Static consistency does not establish runtime
  feasibility. Run a minimal discriminating probe only with existing
  execution authority; otherwise identify the needed check and its impact.
- **Refine against evidence:** Revise or replace the skeleton when a path or
  premise fails instead of forcing local workarounds into an anchored design.
  Re-walk affected paths and contracts after material changes. Preserve valid
  guarantees and settled choices unless the relevant decision owner reopens
  them; escalate consequential product or architecture changes through shared
  deliberation.

Aim for semantic stability (responsibilities, state ownership, effective
contracts and invariants), not fixed class names or file layouts. The skeleton
is a reasoning aid; it need not become a separate artifact, diagram, or
runnable scaffold. Do not invent missing requirements, perform unauthorized
experiments or implement production code to complete it.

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
and observable success. If adopted and authorized for writing, update the
affected design decisions. Flag impacted acceptance or delivery milestones
and preserve unaffected contracts.

## Use structure only when it helps

Maintain a single feature-level `design.md`, using focused Topic subsections
only for questions with real alternatives or consequences. Capture an optional
implementation blueprint when it makes material feasibility reasoning or
implementation drift easier to inspect. Use the smallest useful representation
(conceptual route, diagrams, structural boundaries, critical scenarios or
brief interface/type skeletons); distinguish effective guarantees from
illustrative structure and open proposals. Do not duplicate contracts or
prescribe routine file or class layouts.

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

Use [source investigation](../../engflow-research/references/research-core.md)
to check disputed behavior and version limits. For runtime uncertainty use
[bounded experiments](../../engflow-poc/references/experiment-core.md) only
with execution authority. Design and preview requests alone grant none.
Keep helpers read-only. Use one writer for probes and ensure spawned
processes have stopped before editing.

Explain the finding, conditions and remaining uncertainty in conversation
or the authorized Design. Flag affected records. Keep dependent work
conditional until the prerequisite holds. The design is ready when Implement
can follow critical paths and preserve guarantees without rediscovering the
architecture.
