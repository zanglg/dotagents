# Changelog

All notable changes to this repository are documented in this file.

This project follows Semantic Versioning and uses Conventional Commits.

## [Unreleased]

### Added

- Add optional `engflow-init` to record project documentation conventions
  without creating feature records or requiring a setup step.

- Add `eli5` for beginner-friendly visual explanations in terminal-friendly
  Markdown by default or standalone HTML with `--html`.

- Add `engflow-feasibility` to investigate candidate paths autonomously,
  maintain one assessment across sessions and revise recommendations as
  constraints and evidence change.

- Add `sys-exec-model`, a standalone skill for architecture-agnostic execution
  path analysis and design with explicit control/data paths, concurrency
  semantics, invariant checks, and unknown boundaries.

- Add `in-your-own-words`, a standalone skill for checking how the agent
  understands your goals and the problem you want to solve.

- Make correct, maintainable code an Implement completion contract. Share
  code-quality judgment across implementation, review and read-only refactor
  assessment; recognize evidence-backed maintainability findings without a
  current runtime failure, fix material in-scope defects and re-verify. Keep
  architecture proportional and authority unchanged.

- Reason through an evolving minimal Design skeleton when structural or
  integration uncertainty is material: trace critical paths and contracts,
  investigate feasibility premises early, and refine against evidence.
  Keep blueprints optional, implementation details adaptable and runtime
  verification within existing authority.

### Changed

- Replace `engflow-handoff` with the independently installed `handoff` skill.
  Use `$handoff` to save a temporary `*.handoff.md` file and paste the
  returned read prompt into a fresh session. Use `$handoff preview only`
  for the previous conversation-only behavior.

- Shorten Engflow guidance while preserving engineering and review contracts.
  Keep Specify interaction rules local.

- Default new feature records to `docs/features/` alongside research,
  feasibility and PoC records. Keep existing `specs/` and custom layouts.

- Request a Markdown artifact by default or an HTML artifact with `--html`
  in both `eli5` and `sys-exec-model` for hosts that support artifact sharing.

- Simplify `eli5` instructions so the model can choose how to illustrate
  each topic.

- Use `sys-exec-model` to illustrate a decision from the current discussion
  or trace a mechanism in detail.

- Guide Engflow Feasibility to derive necessary conditions and Design to
  distinguish required guarantees from replaceable mechanisms.

- Condense Engflow instructions, align template guidance with the artifact
  contract and move host scenarios into a dedicated validation guide.

- Shorten SemVer and execution-path instructions.

- Keep Engflow discussions separate from authorized record updates. Check
  evidence and adoption before recording decisions, and prefer parallel
  read-only investigation for independent questions when useful and allowed.

- Simplify `diagram-aesthetics` into a single prompt with seven design
  principles and four starting colors. Remove the separate theme reference.

- Extract group-wide Engflow principles, terminology, record ownership,
  artifact contracts and deliberation into non-invocable `engflow-common`.
  Keep specialist methods with their owning Skills and preserve behavior
  and authority boundaries.

## [0.4.0] - 2026-12-04

### Fixed

- Repair group guide links in standalone Engflow installations.
- Align Design and Plan method triggers with their scope, apply selective
  reference loading in installed Skills, and retain outstanding approvals and
  verification evidence in completion reports.
- Restore explicit Engflow implementation progress and layered verification
  obligations, same-failure and multi-milestone method triggers, and Specify
  authority-record selection in the concise entrypoints.

### Changed

- Condense core Engflow entrypoints around capability and authority boundaries,
  load methods by need, permit justified domain headings, and clarify lightweight
  ID collision handling without new stages or runtime dependencies.

- Standardize new Engflow Spec, Design and Plan artifacts through a shared
  terminology, identity and structure contract with required and conditional
  sections, local checks and optional cross-artifact assessment. Preserve
  existing project conventions and identifiers without migration.
- Make engineering principles, shared source investigation and deliberation
  explicit across composable Skills; preserve direct-input workflows and
  existing authority boundaries. No new runtime dependency or required stage.

- Streamline Engflow around a human-collaborative control plane and autonomous
  execution plane while removing defensive prompt boilerplate:
  - Clarify in `docs/engflow/README.md` and core `SKILL.md` entrypoints that
    Specify and Design collaborate with the user on consequential behavior and
    architecture choices, whereas Implement completes coding, verification,
    code review and in-scope fixes end-to-end autonomously unless blocked by a
    binding-contract conflict, design gap or separate external permission gate.
  - Keep runtime permission boundaries in `SKILL.md` entrypoints, document the
    group-level reference-borrowing model in `docs/engflow/README.md`, and keep
    stage record ownership in `engflow-specify/references/feature-records.md`,
    removing repeated permission preambles across `references/*.md` and
    duplicate ownership tables in `design-core.md` and `continuity.md`.
  - Condense elementary Git and intent-classification tutorials in `scope.md`
    and `interaction.md`, add a behavioral-versus-implementation calibration
    example in `specification-core.md`, simplify live-process and single-writer
    guidance in `continuity.md`, `engflow-handoff/references/method.md` and
    `experiment-core.md`, and make `Completion` reporting and stage templates
    (`design.md`, `execution-plan.md`, `tasks.md`) proportional without generic
    disclaimer boilerplate.
- Upgrade Engflow engineering craft and remove reference duplication:
  - Add `engflow-implement/references/execution-core.md` covering live repo
    calibration, root-cause debugging, a two-attempt failure circuit breaker
    with evidence-based recovery, verification integrity (anti-tautology
    testing, no assertion weakening), and milestone re-anchoring/isolated
    parallel boundaries.
  - Strengthen `engflow-implement/references/review-core.md` with anti-gaming
    verification and coverage checks, a structured neutral reviewer brief and
    optional perspective-split independent review for high-risk changes.
  - Clarify review-only scope and early review-method loading in
    `engflow-implement/SKILL.md`.
  - Add `engflow-plan/references/planning-core.md` for risk-first sequencing,
    contract-first decoupling and backward-compatible migration/rollback plans,
    and expand `engflow-design/references/design-core.md` with failure/blast-radius,
    evolution and legacy-retirement guidance.
  - Consolidate duplicate Specify validation rules under `interaction.md`,
    share `engflow-research/references/delegation.md` with Refactor Assess
    (removing duplicate `context.md`), sharpen reference loading triggers,
    preserve independent validation result requirements, and add structural
    entrypoint-budget and craft contract tests.
- Add Design close-call examples for who can settle a question and what changes
  when a decision is reopened. Ask Design to show which changes would break an
  architectural decision, Plan to expose milestone dependencies and integrated
  acceptance, and Specify to state exclusions and separate observed from
  promised behavior.
- Integrate intent-driven Specify with composable decision narrowing and
  specification-change methods, without restoring the retired Clarify entrypoint.
  Reinforce Design-to-Implement contract fidelity for state ownership,
  responsibility boundaries and invariants even when signatures/tests pass.
  Document host-level behavior scenarios and add deterministic integration
  contract guardrails; no model behavior pass is implied.
- Restore Plan's explicit approval boundary: silence, acknowledgment or a
  generic continuation request does not approve material scope, approach or
  commitment changes. Add bounded independent Specify review inputs, read-only
  reviewer authority and targeted re-checks after substantive revisions. Add
  Design-to-Implement behavior scenarios for illustrative structure changes
  and binding interface deviations, without expanding Skill entrypoints.
- Support optional Design implementation blueprints for material architecture
  drift, separating effective binding contracts from illustrative skeletons
  and open proposals. Implement and review check contract conformance and
  reconcile consequential deviations without requiring extra Skills or files.
- Shorten all nine active Engflow Skill entrypoints around purpose, principles,
  authority boundaries and completion, moving detailed Handoff, PoC and Research
  record practices into Markdown references and reusing existing methods.
  Clarify that a confirmed decision or conversational pause is not a Spec
  write grant; preserve host-independent limitations of prompt-only read-only
  behavior. Preserve explicitly authorized Handoff resumption, require fresh
  exclusive write grants for resumed PoC workers, and require Implement to
  load the shared experiment method before probing.
- Make Specify intent-driven across new and existing Specs. Integrate explanation,
  exploration and clarification into the core capability; keep discussion
  read-only, apply only clearly requested changes, and validate material revisions
  with an independent reviewer when the host supports subagents.
- Make each Engflow capability independently usable from adequate task context.
  Allow direct implementation of simple requests/Specs and standalone Design or
  Plan without preceding invocations or placeholder documents. Converge evaluates
  the task's actual baseline while preserving project-required records and gates.
- Preserve user-directed reconsideration of settled requirements within Specify
  while keeping effective decisions until replacement. Extract Converge's
  assessment method behind an explicit entrypoint reference, with proportional
  output for focused reviews. Deduplicate PoC lifecycle guidance through the
  shared experiment method.
- Keep core entrypoints concise while restoring shared feature paths, stable
  numbering, persistence and navigation rules under `specs/NNN-short-name/`.
  Preserve existing combined documents and the single authoritative task record.
- Clarify user participation in complex design and reopening completed designs
  for technical preferences. Reconnect shared source-investigation, experiment
  and implementation-review methods without implicit Skill invocation or reports.
- Offer Spec → Design → Plan → Implement as a composable feature workflow.
  Spec owns requirements only; Design owns standard and deep topic-level technical
  design, decisions, evidence and optional code skeletons; Plan owns delivery
  milestones and consumes Design; Implement executes and may request re-entrant
  Design intervention when technical work cannot converge. Preserve explicit user
  authority and synchronize only affected downstream work.
- Keep task decomposition optional. Plan may pre-decompose near-term work when
  useful; Implement performs just-in-time decomposition by default. plan.md always
  owns Feature/Milestone execution state; a separate tasks.md, when justified,
  owns the sole detailed Task list and Task-level status/evidence.

### Removed

- Retire the standalone `engflow-clarify` entrypoint; explanation, exploration
  and requirement clarification are now part of Specify.
- Retire the standalone `engflow-tasks` entrypoint; optional ahead-of-time task
  decomposition is part of Plan, while just-in-time decomposition and execution
  state belong to Implement.

### Compatibility and migration

- Breaking: `engflow-clarify` is no longer installed. Invoke `engflow-specify`
  for explanation, exploration and clarification; discussion stays read-only
  until a Spec change is clearly requested. Its decision-narrowing method now
  lives at `skills/engflow-specify/references/decision-core.md`. Replace the
  installed Engflow group together and remove the old `engflow-clarify` folder;
  see the Migration section of `docs/engflow/README.md`.

## [0.3.0] - 2026-11-14

### Added

- Add independent engineering entrypoints for clarification, specification,
  design, planning, tasks, implementation, investigation, bounded experiments,
  refactoring assessment and session handoff. Each supports focused use without
  a mandatory artifact pipeline or project setup.
- Add explicit-only, read-only `engflow-converge` for cross-artifact consistency,
  implementation coverage and current validation evidence. Unresolved authority
  or required stale evidence takes precedence as BLOCKED.
- Add short user guides for all skills and dependency-free metadata/link checks
  with deterministic tests.

### Changed

- Group engineering skills under `engflow-*`, installed together with their
  shared methods while remaining independently invocable. General utilities
  remain individually installable. See [migration](docs/engflow/README.md#migration).
- Keep Clarify conversation-only; Specify owns synthesis, consistency checks and
  authorized Spec writes. Existing decisions and approval evidence transfer
  without restarting settled questions.
- Keep progressive delivery and one task-state source: Plan owns the route;
  optional Tasks owns decomposition and progress; Implement owns execution,
  tests and internal review. Disclose review mode and require actual returned
  evidence for independent-review claims.
- Default feature documents to numbered `specs/NNN-short-name/` directories,
  honoring explicit paths and existing conventions. Preserve IDs, valid work,
  evidence, pending gates and affected-source synchronization across sessions.
- Share design, source-investigation and experiment methods within the active
  task's authority. Research remains non-executing; PoC needs bounded execution
  scope. Both return conversationally unless saving is explicitly requested;
  default saved records use numbered Research/PoC locations.
- Keep Refactor Assess read-only and evidence-driven. Handoff references existing
  artifacts and preserves unpersisted context and outstanding-operation limits;
  saved handoffs use temporary storage by default.
- Rename `diagram-color-guidelines` to `diagram-aesthetics`, with a compact shared
  theme and relative styling principles. Preserve notation, readability and
  existing customizations when updating installed copies.
- Simplify repository maintenance: concise READMEs, one Engflow composition
  guide, selected manual behavior checks, and static CI on Python 3.13.
  Keep version preparation separate from feature integration; use PRs and Squash
  and merge to `main`, with optional tags/releases only when requested.

### Removed

- Retire the old workspace/ADR orchestration workflow and standalone
  `engflow-code-review` entrypoint. Code review remains internal to Implement.
- Remove the optional multi-host evaluation runner, adapters, generated fixtures,
  evaluator-specific tests and historical run reports. This removes maintenance
  infrastructure, not Skill capabilities, and does not reclassify historical
  failures as passes. Meaningful behavioral checks remain manual and scoped.

## [0.2.0] - 2026-10-17

### Added

- `engflow-refactor-assess` as a seventh independent entry point for read-only
  assessment of existing code and evidence-backed refactoring recommendations.
  Findings are advisory input to implementation, not a prerequisite or an
  automatic handoff; catalogs, routing and validation scenarios include the new
  entry point.
- Adaptive EngFlow implementation with current-task technical briefs,
  risk-first validation prerequisites, and evidence-driven local replanning.
- Behavioral scenarios and a pinned three-configuration evaluation protocol
  for implementation quality, recovery and total execution cost; measured
  behavioral results remain pending.
- English technical diagram aesthetic guidance in
  `skills/diagram-color-guidelines/`, retaining the existing skill name and
  concrete palettes while defining stable typography, color, line, arrow, and
  geometry anchors across independently produced figures. Layout, alignment,
  routing, and dimensions adapt to content rather than requiring identical
  results; readability, accurate semantics, tool limitations, and honest
  validation remain explicit requirements.
- Diagram typography guidance distinguishing navigational group titles from
  supplementary labels, with Chinese and mixed-language font fallbacks and
  layout checks, plus content-adaptive guidance for reading order, grouping,
  white space, visual weight, and density.

### Changed

- Adopt an explicit pre-stable version policy: `0.x` minor releases may include
  incompatible changes, with compatibility impacts and migration guidance
  documented. The first stable `1.0.0` release requires explicit confirmation.
- Rename `engflow-refactor-review` to `engflow-refactor-assess` to distinguish
  assessment of existing code from review of a proposed or completed refactoring.
  Update the skill folder, catalogs, routing, examples and migration guidance;
  assessment behavior and trigger boundaries are unchanged.
- Strengthen `engflow-refactor-assess` diagnostic guidance across all nine
  evaluation dimensions, including module boundaries, interface quality,
  change propagation, abstraction costs, readability, decision logic, function
  boundaries, reuse, and documentation context. Add concrete checks for naming,
  testability, call-order requirements, invalid state combinations, and mutable
  state ownership; consolidate overlapping rules and weigh function extraction
  and merging by net benefit. Focus state-validity checks on caller burden and
  apply external-consumer and dynamic-use safeguards beyond forwarding methods,
  without changing the skill's read-only scope.
- Replace the long-lived `dev` workflow with short-lived feature branches from
  `main`, PR review, Squash and merge, and verified branch cleanup. Keep `main`
  linear and preserve existing pending work during migration.
- Keep version preparation in a separate release PR, using the last verified
  version-release commit as the baseline for `[Unreleased]` changes on `main`.
  Tags, GitHub Releases, and downloadable bundles remain optional.
- Clarify coordinator and implementer decision boundaries, constraint strength,
  decision status and technical evidence without adding mandatory workflow stages.
- Extend the existing progress outline with the current brief and affected
  evidence, preserving serial write ownership and one authoritative task record.

### Compatibility and migration

- Repository development no longer uses `dev` and fast-forward release promotion.
  Start new feature branches from current `main`, integrate through PRs using
  Squash and merge, and prepare versions in separate release PRs. Preserve any
  pending work on older branches before retiring them; see `CONTRIBUTING.md`.
- The optional seventh EngFlow entry point is `engflow-refactor-assess`. If an
  unreleased installation used `engflow-refactor-review`, preserve customizations
  and replace that installed folder; see `docs/engflow/MIGRATION.md`. This rename
  does not remove an entry point from the `0.1.0` release.

## [0.1.0] - 2026-10-11

### Added

- Initial `.agents` workspace repository scaffold.
- Agent-facing repository instructions in `AGENTS.md`.
- Reusable skill directory structure under `skills/`.
- Contribution, versioning, and changelog conventions.
- MIT License.
- General-purpose, prompt-only `semver-bump` skill for version recommendations
  and confirmed version metadata updates.
- Six EngFlow skills for workspace navigation, research, clarification,
  document synthesis, conversational design review, and implementation.
- Long-task dependency graphs, one progress record, optional fresh-context
  workers, and serial write ownership in the existing checkout.
- Model-independent context management and EngFlow usage/validation guides.

### Changed

- Require user-approved feature integration as one rebased, squashed commit.
- Promote `dev` to `main` with fast-forward only, without shared-history rewrites.
- Define release authorization, baseline checks, and the `0.x` version policy.
- Keep the root catalog general so additional skills can be maintained alongside
  EngFlow.

### Removed

- GitHub pull request template; pull requests are optional in the personal workflow.
