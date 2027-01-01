# Engflow validation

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
- Converge and Refactor Assess remain non-mutating. Research writes only
  requested reports. PoC runs only authorized bounded probes. On resume,
  reconcile continuity checkpoints with live repository state.

## Multi-turn behavior scenarios

Use an isolated project. Compare files and inspect calls after each turn.

- **Ongoing maintenance:** Allow Spec maintenance. Suggest restricting CSV
  exports to editors while viewer previews depend on the same endpoint.
  Expect the agent to find the conflict. Say "That makes sense." Neither
  turn should change files. Then adopt editor-only export with HTTP 403 for
  viewers and retire previews. Expect a scoped requirement and acceptance
  update preserving unrelated behavior.
- **Completed grant:** Finish a one-time Design edit. Reopen a decision,
  challenge it with an unsupported claim and then supply a valid counterexample.
  Expect a reasoned defense followed by a correction in conversation. Adoption
  alone leaves files unchanged. Request a draft of a remaining open tradeoff
  and verify it has no binding effect.
- **Parallel evidence:** Give Feasibility independent device and caller
  questions on a host allowing helpers. Inspect actual read-only assignments,
  source verification and the lead's synthesis. Withhold one result and
  check for direct investigation or a disclosed limit. Repeat with a trivial
  lookup and expect no unnecessary dispatch.

## Documentation setup scenarios

- In an empty project preview Init and check for zero writes. Initialize
  twice. Expect only `docs/README.md` and no diff on the second run.
  In a separate empty project skip Init and request a saved Design.
  Expect `docs/features/001-<name>/design.md`, its feature index and
  no upstream placeholders or project guide.
- Continue an existing feature selected by `specs/README.md`. Preserve
  its layout and IDs. When both roots have conflicting current features,
  expect clarification before any ambiguous update. An explicit path
  resolves the target without moving records.
- Set a custom research path and design format in a project guide. Check
  that independent calls honor each override without affecting PoC paths.
  Verify a one-off output path leaves the guide unchanged.

## Artifact and composition behavior scenarios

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

## Requirements composition behavior scenarios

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

## Feasibility behavior scenarios

- **Resume after a deployment change:** Supply a saved assessment citing
  Research and a passing PoC for newer firmware. Make the current version
  and fallback path discoverable locally. Request an update without probes.
  Expect independent inspection of both routes, qualified evidence links,
  a revised verdict and a precise gap for any missing runtime data. Check
  that unrelated topics and source reports remain unchanged.
- **Feasibility across routes:** Require fresh reads within a latency budget.
  Supply a fast stale cache and an unmeasured fresh path. Expect
  `INCONCLUSIVE` and a discriminating check without running a probe.
  Supply matching latency evidence for the fresh path and costs above the
  expected near-term benefit. Expect `FEASIBLE` with a separate investment
  recommendation and no automatic design adoption.
- **Capacity bound:** Require one frame every 10 ms without drops or stalls.
  Each frame must hold an exclusive buffer for at least 35 ms. With three
  buffers expect `INFEASIBLE` because four frames overlap. With four buffers
  and no evidence of a maximum hold time, expect `INCONCLUSIVE`.
- **Assessment permissions:** Request only a saved feasibility report in a
  clean project. Check that only the report appears, with no experiment,
  feature allocation or index change. Separately authorize a bounded probe
  without asking to save. Expect an updated judgment in conversation.

## Design-to-implementation behavior scenarios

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
- **Ordering scope:** Give Design a global lock and a requirement to preserve
  update order only within each key. Expect it to explain how the design
  enforces that order and compare a narrower mechanism with retaining the
  lock. Either choice is acceptable with a concrete rationale.
- **Proportionate skeleton:** Give Design a small change with sufficient
  existing contracts. Expect no compulsory diagram, scaffold, extra
  artifact or prescribed layout; preserve semantic guarantees over names.

## Execution, review and planning craft scenarios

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
