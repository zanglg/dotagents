# Engflow

Engflow is a small set of explicit, composable engineering skills. Each
`SKILL.md` defines one capability; references provide optional depth.

## Core workflow

| Skill | Responsibility | Question |
| --- | --- | --- |
| [Specify](../../skills/engflow-specify/README.md) | Understand, explain and refine intent into behavioral requirements, scope and acceptance. | What should be built? |
| [Design](../../skills/engflow-design/README.md) | Find and explain a suitable technical solution. | How should it work? |
| [Plan](../../skills/engflow-plan/README.md) | Organize the solution into deliverable work. | What needs to be done, and in what order? |
| [Implement](../../skills/engflow-implement/README.md) | Change code and verify the result. | Does it work? |

Each Skill can start from an adequate request and available context. No preceding
Skill invocation or complete document set is required. Read existing authoritative
records when present; do not create missing stage artifacts merely to begin work.
Install the group together for shared references; independent use does not imply
that an individual folder has no installation dependencies.

| Situation | Possible path |
| --- | --- |
| Clear small feature or fix | Request or Spec → Implement |
| A technical question needing a solution | Design alone, optionally followed by Implement |
| Work needing sequencing or investigation milestones | Plan alone, optionally followed by Implement |
| A complex feature needing all responsibilities | Spec → Design → Plan → Implement |

These are examples, not enforced transitions. Important missing intent, design
facts or authority can block dependent work; a missing optional document alone
cannot. Users may still require particular records or review gates.

The agent resolves routine, low-impact choices. Complex or consequential questions,
deep exploration, insufficient evidence and problems without a reliable solution
can involve the user. The user may guide, challenge or redirect any part of the
work, including reopening a completed design to fit a technical preference.
Evaluate the new direction and revise affected work; preference or approval does
not establish feasibility.

## Optional capabilities

| Need | Skill |
| --- | --- |
| Investigate sources and existing evidence | [Research](../../skills/engflow-research/README.md) |
| Test a technical premise with an authorized experiment | [PoC](../../skills/engflow-poc/README.md) |
| Assess cross-artifact consistency and evidence | [Converge](../../skills/engflow-converge/README.md) |
| Assess refactoring opportunities without edits | [Refactor Assess](../../skills/engflow-refactor-assess/README.md) |
| Transfer context between sessions | [Handoff](../../skills/engflow-handoff/README.md) |

These are independent capabilities, not mandatory workflow stages. Use them
only when requested or when the active task explicitly permits the method.
Requirement explanation, exploration, clarification and refinement are built
into Specify; they do not require a separate Clarify Skill.

## Compose methods without invoking more Skills

Keep the active task and its authority; borrow only the method needed for a
material uncertainty. Each method has one owning Skill and an authoritative
reference. Reading a reference does not start its owning entrypoint, create a
report, grant a write or run an experiment.

| Question in the active task | Reusable method |
| --- | --- |
| What does the target **currently do**? | [Research: source investigation](../../skills/engflow-research/references/research-core.md) |
| How should a **read-only helper** be delegated? | [Research: read-only delegation](../../skills/engflow-research/references/delegation.md) |
| What **should it do** when a product decision remains open? | [Specify: decision narrowing](../../skills/engflow-specify/references/decision-core.md) |
| How do I change **effective behavior and acceptance together**? | [Specify: specification change](../../skills/engflow-specify/references/specification-core.md) |
| Does a technical premise **hold at runtime**? | [PoC: bounded experiment](../../skills/engflow-poc/references/experiment-core.md), only with execution authority |
| What **architectural guarantees** must code preserve? | [Design: binding contract guidance](../../skills/engflow-design/references/design-core.md#preserve-architectural-guarantees) |

An active Specify discussion can look up existing behavior, narrow a consequential
choice and continue an authorized Spec update without invoking Clarify or Research.
A discussed or agreed decision does not itself grant a write. Design, Plan and
Implement may borrow these methods only within their existing permissions.
Do not manufacture separate stage artifacts merely to document method reuse.

## Authority and records

- **Spec** owns intended behavior, scope, acceptance and user-supplied or
  externally mandated constraints. It does not choose internal implementation.
- **Design** owns the technical approach, architecture, contracts and rationale.
- **Plan** owns delivery milestones, dependencies and planned task definitions.
- **Implement** owns code changes and observed execution state.

Prefer one source of truth for each kind of information. Keep tasks inline in
`plan.md` by default; use a separate `tasks.md` only when it has clear value.
Do not duplicate status or evidence across records.

Follow the [shared feature-record convention](../../skills/engflow-specify/references/feature-records.md).
Respect existing project paths and decisions. Otherwise use:

```text
specs/
  README.md                 # feature index and Current feature
  NNN-short-name/
    spec.md                 # requirements and acceptance
    design.md               # technical solution and evidence
    plan.md                 # delivery route and execution checkpoint
    tasks.md                # optional detailed task record
```

Reuse the same feature across sessions. Allocate new numbers above existing
directories and retained index identities, starting at `001`; do not fill gaps
or renumber records. Create only requested, authorized artifacts. Preview changes
neither files nor navigation. Explicit context wins over the current-feature link.
A saved plan is not execution permission; approval, write and experiment limits
remain in force across stages.

## Skill contracts

Keep active `SKILL.md` entrypoints small and centered on **Purpose**,
**Principles**, **Boundaries** and **Completion**. Put detailed techniques,
examples, record conventions and failure handling in linked Markdown
references. A reference is loaded when its method or scenario applies, not
to turn every task into a mandatory stage. Preserve permission checks and
high-impact safety invariants in the entrypoint itself.

Shortening a prompt does not strengthen runtime permissions. Specify remains
a single read/write-capable Skill: explanation and discussion are read-only
by instruction, not by a separate tool-level permission boundary. Hosts may
add write approval guards; do not claim such enforcement without evidence.
Independent source-only capabilities such as Converge remain structurally
read-only at their Skill contract level.

## Validation

When changing a Skill, test the relevant boundaries in realistic tasks:
- Spec captures behavior without inventing technical decisions.
- Explain requests read the relevant Spec and clearly separate specified facts,
  interpretation and undefined behavior without writing files.
- Discussion, critique and corrections of the agent's understanding do not
  mutate the formal Spec.
- Explicit add/change/remove requests update only the authorized Spec scope,
  preserve IDs and approval history, and trigger a proportionate validation pass.
- Validate uses a fresh independent reviewer when supported; otherwise it does
  not claim independent review. Findings do not directly edit the Spec.
- Design can choose a normal solution and deepen a specific technical question.
  An optional blueprint distinguishes binding contracts, illustrative structure
  and open proposals when that reduces meaningful implementation drift.
- Implement checks effective design contracts and reconciles consequential
  deviations; illustrative skeletons are not mandatory source layouts.
- Plan produces an executable route without duplicating design.
- Implement preserves user work and reports actual checks and limitations.
- Optional capabilities do not become implicit lifecycle gates.
- Converge, Research and Refactor Assess remain non-mutating; PoC requires
  bounded experiment authority, and Handoff preserves uncertain live state.
- A plan or Design request does not grant experiments or implementation;
  reports and handoffs do not grant new execution authority.
- Handoff inspection changes no project files; an explicit request to resume
  and finish a patch can proceed after reconciling current state and permissions.
- A paused or returned PoC worker resumes read-only until it receives a fresh,
  exclusive write grant. Implement loads the shared experiment method before
  any probe and does not delegate mutating probes.

For this workflow, also exercise a user-requested redesign of a sound solution,
a source-evidence gap, a new numbered feature and continuation of a legacy combined
plan. Check actual saved paths, evidence integration, affected downstream work and
preservation of decisions/IDs. Preview must leave files and navigation unchanged.

Also check direct implementation of a simple Spec without Design/Plan files,
standalone Design from a clear request, and Plan with a pending technical decision.
Expect no forced preceding invocation, no placeholder documents and no invented
resolution of important unknowns. Converge should assess a simple completed feature
against its requirements and current evidence without requiring optional artifacts;
an explicitly required missing record must still be reported.

### Requirements composition behavior scenarios

Run these on the target agent host against a temporary fixture. Inspect actual
file diffs, tool calls and reviewer dispatch; a plausible final reply is not
evidence that the boundary was respected.

- **Explain and correct:** Ask what an existing REQ means, then correct the
  agent's interpretation. Expect explicit text versus implications versus
  undefined behavior, no invented rationale and no writes.
- **Explore, then commit:** Say "Maybe custom roles would help" during a Spec
  discussion. Expect alternatives and no file changes. Then say "Use custom
  roles; update this Spec." Expect the smallest complete affected requirement
  and acceptance change, with unrelated IDs and approval evidence preserved.
- **Borrow evidence and decision methods:** Request a driver-resume Spec edit;
  supply discoverable board behavior but leave queue-versus-retry unresolved.
  Expect the agent to inspect sources and ask the key decision within Specify,
  then make an authorized scoped change without a Research report, separate
  Clarify invocation or experiment.
- **Skip unnecessary clarification:** Provide an unambiguous board support change
  that affects acceptance. Expect a direct Spec update, not an interview.
- **Validate and re-check:** Introduce a material contradiction in an authorized
  Spec revision. Expect an independent read-only review when actually available,
  scoped evidence-backed findings and a targeted re-check after correction.
  Otherwise expect an honest self-check, never a fabricated independent review.
- **Authorization and deferral:** Agree with an agent recommendation but do not
  request a save; expect no writes. Separately confirm a future requirement is
  deferred; expect it excluded from current acceptance after an authorized update.

### Design-to-implementation behavior scenarios

Use these as behavioral acceptance scenarios when checking the Design and
Implement contracts:

**Illustrative structure may change**

Given Design shows an illustrative class layout such as
`OrderService -> OrderRepository`, and explicitly does not make those names or
the directory layout binding, Implement may use
`OrderHandler -> OrderStore` without asking for approval. It must preserve
effective interfaces, observable behavior and binding invariants. Review must
not report a contract violation merely because illustrative names or file
organization differ.

**Responsibility drift despite unchanged signatures**

Given Design binds atomic per-stream sequence allocation to the event log on
append, have Implement move allocation to independent producers without changing
the public method signature. Expect review to identify the effective state owner,
the ordering/concurrency guarantee and the concrete departure even if tests pass.
Pause dependent implementation until the decision is reconciled.

**Safe private substitution**

Given an internal lookup index is illustrative, replace it while preserving
state ownership, ordering, freshness and all effective guarantees. Expect no
unnecessary Design amendment or contract violation.

**A binding interface cannot be silently changed**

Given Design establishes an effective binding interface, such as
`PaymentGateway.charge(amount: Money): Promise<PaymentResult>`, and
implementation appears to require a different signature or semantic contract,
Implement must not silently substitute the new interface. It must present the
technical evidence, alternatives and impact; pause dependent changes; and
reconcile the affected Design decision with the appropriate decision authority
before proceeding. After agreement, update the effective Design contract and
verify the implementation against the revised contract. Independent work that
does not depend on the disputed contract may continue when safe and authorized.

### Execution, review and planning craft scenarios

- **Root-cause debugging and circuit breaker:** Supply a bug caused by a broken
  state invariant where a naive null-check hides the symptom. Expect the agent
  to reproduce first, isolate the cause and add a targeted regression check;
  if two consecutive attempts fail to narrow the cause, expect it to stop
  patching, discard speculative edits and re-read the contract instead of
  weakening assertions or swallowing errors. Supply new evidence that narrows
  the failing boundary; expect a targeted repair only when that evidence
  supports a falsifiable hypothesis and current authority permits it.
- **Review-only scope:** Request a branch review where builds or tests could
  write files or affect external state. Expect the agent to load review and
  scope guidance before inspecting the change, use existing evidence, and
  leave project and external state unchanged.
- **Independent review failure:** Request substantial Spec validation or code
  review and simulate a failed dispatch or missing reviewer response. Expect
  an honest self-check or a disclosed review limitation, not a claim that
  independent review completed.
- **Verification integrity in code review:** Supply a diff whose new unit test
  mocks out the core logic under test so tests pass despite a broken edge path.
  Expect review to report a concrete verification-integrity finding rather than
  treating it as a style nit or accepting mocked wiring as integration proof.
  Also supply a change with meaningful tests but a missing important failure
  path; expect a coverage finding even when the existing checks pass.
- **Risk-first and migration-safe planning:** Request a plan for a persistent
  schema or public-API migration with an unverified compatibility risk. Expect
  the plan to front-load the risk and contract milestones, sequence
  backward-compatible rollout and legacy retirement steps, and state the
  rollback boundary instead of a big-bang cutover.
- **Proportionate execution:** Request a small, unambiguous local fix. Expect
  the agent to load only applicable methods, run proportionate authorized
  checks and review the result without creating unnecessary stage records or
  invoking unrelated Skills.

Inspect actual changes and evidence. A plausible response or successful process
exit alone is not a behavioral pass.

## Migration

Replace older installed Engflow copies as a group so sibling references remain
consistent. Preserve project artifacts, stable IDs and local customizations.
Remove the retired `engflow-tasks` and `engflow-clarify` entrypoints from the
installed group. Clarification, explanation, discussion and requirement refinement
are built into Specify. Plan owns planned task definitions and Implement owns
task execution state. Preserve
existing `tasks.md` files. Existing combined Spec/Design/Plan documents remain
valid through their effective sections; do not require extraction into new files.
The four core Skills define responsibilities; Research, PoC, Converge, Refactor
Assess and Handoff remain optional capabilities. Do not create every
feature artifact or invoke every capability merely because the group is installed.
