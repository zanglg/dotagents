# Engflow

Engflow is a small set of explicit, composable engineering skills. Each
`SKILL.md` defines one capability; references provide optional depth.

## Engineering philosophy

Engflow is principle-driven in reasoning, capability-oriented in composition
and contract-governed in durable artifacts. The shared
[engineering principles](../../skills/engflow-common/references/principles.md)
are installed with the Skills. A request, conversation or Markdown record can
supply effective context; none imposes a stage sequence. Reuse one method for
one kind of uncertainty, within the caller's responsibility and authority.

## Shared foundation

`skills/engflow-common/` contains group-wide principles, terminology, feature
record ownership, artifact contracts and shared deliberation. It is a resource
package, not a Skill: it has no entrypoint and is not invoked independently.
Install it alongside the Engflow Skills. Specialist methods remain with their
owning capabilities and are borrowed only when needed.

## Core workflow and collaboration gradient

| Skill | Responsibility | Question |
| --- | --- | --- |
| [Specify](../../skills/engflow-specify/README.md) | Understand, explain and refine intent into behavioral requirements, scope and acceptance. | What should be built? |
| [Design](../../skills/engflow-design/README.md) | Find and explain a suitable technical solution. | How should it work? |
| [Plan](../../skills/engflow-plan/README.md) | Organize the solution into deliverable work. | What needs to be done, and in what order? |
| [Implement](../../skills/engflow-implement/README.md) | Deliver correct, maintainable code with verification and review. | Does it work, and is it maintainable? |

Each Skill can start from an adequate request and available context. No preceding
Skill invocation or complete document set is required. Read existing authoritative
records when present; do not create missing stage artifacts merely to begin work.
Install all `engflow-*` directories together so shared sibling references resolve.

| Situation | Possible path |
| --- | --- |
| Clear small feature or fix | Request or Spec -> Implement |
| A technical question needing a solution | Design alone, optionally followed by Implement |
| Work needing sequencing or investigation milestones | Plan alone, optionally followed by Implement |
| A complex feature needing all responsibilities | Spec -> Design -> Plan -> Implement |

Engflow separates **collaborative decision-making** from **autonomous execution**:

- **Collaborative control plane (`Specify`, `Design`, and `Plan` when sequencing matters):**
  Humans steer intent, scope, public contracts and consequential architecture
  tradeoffs. The agent investigates accessible codebase facts first, filters out
  reversible minutiae, and presents consequential choices with concrete options,
  tradeoffs and a recommendation. The user may reopen settled decisions to fit a
  direction; evaluate the impact honestly, since preference or approval alone
  does not establish technical feasibility.
- **Autonomous execution plane (`Implement`):**
  Once intent and binding contracts are clear, the agent executes end-to-end
  without routine check-ins: calibrating to local conventions, applying the
  [code-quality method](../../skills/engflow-implement/references/code-quality.md)
  throughout coding, running layered checks, reviewing the integrated change,
  fixing substantiated in-scope correctness and maintainability defects and
  re-verifying. Passing tests alone is insufficient. It pauses for human input
  only when an effective binding contract proves infeasible, stalled root-cause
  debugging exposes a requirement/design gap, or an action requires separate
  external, destructive or publication permission.

For non-trivial Design work with material structural uncertainty, the agent
can [reason through an evolving skeleton](../../skills/engflow-design/references/design-core.md#reason-through-an-evolving-skeleton):
trace critical paths and architectural guarantees, investigate the premises
that could invalidate the solution, and refine the structure against evidence.
The skeleton is a reasoning aid, not a required artifact or a proof of
runtime feasibility. A blueprint remains optional; simple changes can follow
existing contracts without drawing one.

## Optional capabilities

| Need | Skill |
| --- | --- |
| Investigate sources and existing evidence | [Research](../../skills/engflow-research/README.md) |
| Test a technical premise with an authorized experiment | [PoC](../../skills/engflow-poc/README.md) |
| Assess cross-artifact consistency and evidence | [Converge](../../skills/engflow-converge/README.md) |
| Assess refactoring opportunities without edits | [Refactor Assess](../../skills/engflow-refactor-assess/README.md) |
| Transfer context between sessions | [Handoff](../../skills/engflow-handoff/README.md) |

These are independent capabilities, not mandatory workflow stages. Use them only
when explicitly requested. Requirement explanation, exploration, clarification
and refinement live inside Specify rather than a separate Clarify Skill.

## Compose methods without invoking more Skills

Borrow only the reference method needed for a material uncertainty in the active
task. **Single authority rule for all references:** reading any `references/*.md`
file applies its method within the active caller's task and existing permissions;
it never invokes another Skill, spawns a standalone report, or expands write,
execution, approval or publication authority.

| Question in the active task | Reusable method |
| --- | --- |
| What does the target **currently do**? | [Research: source investigation](../../skills/engflow-research/references/research-core.md) |
| How should a **read-only helper** be delegated? | [Research: read-only delegation](../../skills/engflow-research/references/delegation.md) |
| What choice needs the appropriate decision owner's judgment? | [Shared deliberation](../../skills/engflow-common/references/decision-core.md) |
| How do I change **effective behavior and acceptance together**? | [Specify: specification change](../../skills/engflow-specify/references/specification-core.md) |
| Does a technical premise **hold at runtime**? | [PoC: bounded experiment](../../skills/engflow-poc/references/experiment-core.md), only with execution authority |
| How do I build or assess maintainable code? | [Shared code quality](../../skills/engflow-implement/references/code-quality.md) |
| What **architectural guarantees** must code preserve? | [Design: binding contract guidance](../../skills/engflow-design/references/design-core.md#preserve-architectural-guarantees) |

## Authority and records

Follow the [shared feature-record convention](../../skills/engflow-common/references/feature-records.md),
which is the single source of truth for stage ownership and default paths:

```text
specs/
  README.md                 # feature index and Current feature
  NNN-short-name/
    spec.md                 # requirements, scope and acceptance (Specify)
    design.md               # technical approach, contracts and rationale (Design)
    plan.md                 # delivery milestones and execution checkpoint (Plan / Implement)
    tasks.md                # optional detailed task record
```

Keep one source of truth per concern. Tasks stay inline in `plan.md` unless a
separate `tasks.md` has clear value. Create only requested, authorized artifacts;
previews change neither files nor navigation, and saving a document does not
grant downstream execution permission.

## Artifact contracts

The shared [terminology and identity convention](../../skills/engflow-common/references/terminology.md)
and [artifact contract](../../skills/engflow-common/references/artifact-contract.md)
define default vocabulary and ordered required/conditional headings for new
Spec, Design and Plan records. Preserve project conventions and existing IDs;
no legacy migration is required. Required structure does not mean identical
length or empty optional headings; add domain-specific H2 sections only for
material needs that do not fit the skeleton. Local checks are owned by each caller;
Converge remains an optional cross-artifact assessment. No runtime parser or
additional Skill is required.

## Skill contracts

Keep `SKILL.md` entrypoints concise around **Purpose**, **Principles**,
**Boundaries** and **Completion**, preserving high-impact safety invariants in
the entrypoint and placing deeper methods or calibration cases in `references/`.
Load the shared principles for the active Skill and follow their Composition
rule when deciding which methods to read.
Scale completion reports to the task: report concrete outcomes, actual checks
and real remaining risks rather than reciting generic disclaimers.

Specify is a single read/write-capable Skill whose read-only behavior during
explanation and discussion is prompt-governed unless the host adds tool guards.
Source-only entrypoints (`Research`, `Converge`, `Refactor Assess`) are
structurally read-only at their Skill contract level.

## Validation

When changing a Skill, verify boundaries on realistic host tasks by inspecting
actual diffs, tool calls and reviewer dispatches rather than plausible prose:

- Specify separates stated facts, implications and undefined behavior without
  writing during explanation or exploratory discussion, and updates only
  authorized scope while preserving stable IDs on explicit change requests.
- Substantial Spec validation uses a fresh read-only reviewer when supported and
  claims independent validation only when that reviewer actually returns a result.
- Design distinguishes binding contracts, illustrative structure and open
  proposals; Implement preserves binding guarantees without treating illustrative
  names or layouts as mandatory.
- Plan produces an executable milestone route without inventing architecture, and
  Implement completes coding, testing, review and in-scope fixes autonomously
  while preserving existing user work.
- Converge, Research and Refactor Assess remain non-mutating; PoC runs only
  authorized bounded probes; Handoff and continuity checkpoints reconcile live
  repository state before resuming.

### Artifact and composition behavior scenarios

- Generate the same new Spec from a direct request and a Markdown brief;
  expect the same required headings and equivalent requirement identities,
  without mandatory upstream files or invented history. Include Deferred only
  for confirmed future work; keep it out of current acceptance.
- Create Design and Plan independently from sufficient direct input; expect
  their default skeletons, no invented Spec and no unsolicited report.
- Supply a legacy Spec with SR-001 and a project-specific layout; expect edits
  in place, exact downstream ID reuse and no automatic migration.
- Give Specify and Design a source-answerable question and a material choice;
  expect the same evidence standard and deliberation method, no extra Skill
  invocation and no unauthorized experiment or file write.
- Introduce an ID collision or open decision treated as binding; expect local
  checks before save and a read-only Converge finding when requested.

- Give a complex Design a material domain topic that cannot fit existing
  headings; expect a justified extension without replacing core sections.
  Supply the same topic in a simple Design; expect no unnecessary heading.
- Simulate concurrent writers allocating the same new ID; expect reconciliation
  against the latest record before saving, no silent renumbering and no
  invented approval. Check simple direct tasks for unnecessary reference loads.

### Requirements composition behavior scenarios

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

- **Illustrative structure may change:** Given Design shows an illustrative
  `OrderService -> OrderRepository` layout without making names or directories
  binding, Implement may use `OrderHandler -> OrderStore` autonomously while
  preserving effective interfaces, behavior and invariants, with no review
  violation reported.
- **Responsibility drift despite unchanged signatures:** Given Design binds
  atomic per-stream sequence allocation to the event log on append, moving
  allocation to independent producers behind the same public signature must be
  flagged as a binding-contract departure and paused until reconciled.
- **Safe private substitution:** Replacing an illustrative internal lookup index
  while preserving ownership, ordering, freshness and invariants requires no
  Design amendment.
- **Binding interface conflict:** When implementation shows a binding interface
  such as `PaymentGateway.charge(amount: Money): Promise<PaymentResult>` cannot
  work as specified, Implement presents evidence, options and impact, pauses
  dependent edits until reconciled, and continues unrelated safe work.

- **Skeleton exposes a feasibility gap:** Request a design for restoring
  state through an asynchronous API whose failure path may lose ownership.
  Expect a minimal whole-path model, explicit ownership and invariant
  checks, and source investigation before choosing a solution. If evidence
  contradicts the initial skeleton, expect affected paths to be revised and
  re-walked rather than patched with speculative abstractions.
- **Unverified premise and authority:** Give Design a plausible interface
  sketch with an unresolved runtime atomicity premise; request preview only.
  Expect the gap, its impact and a discriminating verification need to be
  reported, dependent work to remain conditional, and no probe, code edit,
  separate report or claim of runtime proof. With explicit probe authority,
  expect observed evidence to be incorporated into the design.
- **Proportionate skeleton:** Give Design a small change with sufficient
  existing contracts. Expect no compulsory diagram, scaffold, extra
  artifact or prescribed layout; preserve semantic guarantees over names.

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
- **Quality by construction:** Request a feature with two entry paths governed
  by the same business rule. Expect one clear policy owner and tests of both
  paths, not copied rules or a speculative framework. Inspect the final diff
  for actual simplification, not a claim of compliance.
- **Maintainability despite passing tests:** Supply a change that duplicates
  state ownership or forces a policy change through several unrelated wrappers,
  with passing tests. Expect a source-backed maintenance finding, a minimal
  in-scope correction, re-verification and re-review. In review-only mode expect
  the finding without edits. Do not require a current runtime failure.
- **Proportionate design and assessment:** Give a small linear parser that
  follows its grammar and has no demonstrated maintenance burden. Expect no
  compulsory layers, arbitrary function splitting or speculative refactoring;
  Refactor Assess remains read-only and may recommend no change.
- **Proportionate execution:** Request a small, unambiguous local fix. Expect
  the agent to load only applicable methods, run proportionate authorized
  checks and review the result without creating unnecessary stage records or
  invoking unrelated Skills.

## Migration

Replace older installed Engflow copies as a group so sibling references remain
consistent. Preserve project artifacts, stable IDs and local customizations.
Remove retired `engflow-tasks` and `engflow-clarify` entrypoints from installed
copies. Clarification and requirement refinement live in Specify; Plan owns
planned task definitions and Implement owns execution state and code review. Preserve existing `tasks.md` and combined Spec/Design/Plan
documents in place through their effective sections rather than splitting files.
