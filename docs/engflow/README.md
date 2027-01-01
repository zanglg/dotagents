# Engflow

Engflow is a small set of explicit, composable engineering skills. Each
`SKILL.md` defines one capability; references provide optional depth.

## Engineering philosophy

Start with the question you need to answer. Each Skill follows the same
[engineering principles](../../skills/engflow-common/references/principles.md)
and can work from a request, conversation or existing record.

Evaluate suggestions independently, investigate accessible facts, and involve
the decision owner in consequential choices. Preserve the existing agreement
while exploring alternatives. A challenge may reveal an error or confirm
the original reasoning. Explain which evidence made the difference.

## Shared foundation

`skills/engflow-common/` contains group-wide principles, terminology, feature
record ownership, artifact contracts and shared deliberation. It is a resource
package, not a Skill: it has no entrypoint and is not invoked independently.
Install it alongside the Engflow Skills. Specialist methods remain with their
owning capabilities and are borrowed only when needed.

## Core workflow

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

Users decide scope, public contracts and costly tradeoffs. The agent checks
facts, explains options and resolves routine details within scope. Once
implementation is authorized, it codes, verifies, reviews and fixes defects
autonomously. If a contract proves infeasible or permissions run out, it
pauses affected work and continues independent tasks.

When integration is uncertain, Design can
[reason through an evolving skeleton](../../skills/engflow-design/references/design-core.md#reason-through-an-evolving-skeleton)
to trace ownership, failures and recovery. The sketch is optional and cannot
establish runtime behavior.

## Optional capabilities

| Need | Skill |
| --- | --- |
| Investigate sources and existing evidence | [Research](../../skills/engflow-research/README.md) |
| Judge whether a feature can meet its constraints and merits further work | [Feasibility](../../skills/engflow-feasibility/README.md) |
| Test a technical premise with an authorized experiment | [PoC](../../skills/engflow-poc/README.md) |
| Assess cross-artifact consistency and evidence | [Converge](../../skills/engflow-converge/README.md) |
| Assess refactoring opportunities without edits | [Refactor Assess](../../skills/engflow-refactor-assess/README.md) |

These are independent capabilities, not mandatory workflow stages. Use them only
when explicitly requested. Requirement explanation, exploration, clarification
and refinement live inside Specify rather than a separate Clarify Skill.

Start with Feasibility when the decision is whether to pursue an idea.
It investigates accessible facts autonomously and borrows Design's
critical-path reasoning. Maintain one assessment across sessions when
requested. Keep topics inline by default and [reassess](../../skills/engflow-feasibility/references/continuity.md)
related conclusions when constraints or evidence change.
Authorize bounded experiments separately or bring back PoC evidence for
reassessment. A verdict leaves requirements and design decisions unchanged.
An optional saved assessment follows the [assessment record convention](../../skills/engflow-feasibility/references/records.md)
without creating a feature or changing the current feature.

For cross-session transfer, install [handoff](../../skills/handoff/README.md)
separately. Engflow can resume from existing records without it.

## Compose methods without invoking more Skills

Borrow only the reference method needed for a material uncertainty in the active
task. **Single authority rule for all references:** reading any `references/*.md`
file applies its method within the active caller's task and existing permissions;
it never invokes another Skill, spawns a standalone report, or expands write,
execution, approval or publication authority.

The active Skill owns the outcome. Methods supply the reasoning. Where
permitted, prefer parallel read-only helpers for independent investigations
that justify the overhead. The lead verifies decisive claims, resolves
conflicts and handles authorized updates. Keep independent review separate
from the investigation that produced the proposal. Converge starts no
workers. A research assignment never authorizes a probe.

| Question in the active task | Reusable method |
| --- | --- |
| What does the target **currently do**? | [Research: source investigation](../../skills/engflow-research/references/research-core.md) |
| How should a **read-only helper** be delegated? | [Research: read-only delegation](../../skills/engflow-research/references/delegation.md) |
| What choice needs the appropriate decision owner's judgment? | [Shared deliberation](../../skills/engflow-common/references/decision-core.md) |
| Is this issue ready to record, and may I write it? | [Persistence](../../skills/engflow-common/references/persistence.md) |
| How do I change **effective behavior and acceptance together**? | [Specify: specification change](../../skills/engflow-specify/references/specification-core.md) |
| Does a technical premise **hold at runtime**? | [PoC: bounded experiment](../../skills/engflow-poc/references/experiment-core.md), only with execution authority |
| How do I build or assess maintainable code? | [Shared code quality](../../skills/engflow-implement/references/code-quality.md) |
| What **architectural guarantees** must code preserve? | [Design: binding contract guidance](../../skills/engflow-design/references/design-core.md#preserve-architectural-guarantees) |

## Authority and records

Update records per settled issue. Check evidence, adoption of material choices
and write authority separately. Discussion stays in conversation even under
ongoing maintenance. A completed one-time edit grants no continuing access.
Save explicitly requested drafts with open decisions labeled. Observed
execution checkpoints and handoffs can record genuine blockers.

## Optional documentation setup

Use [Init](../../skills/engflow-init/README.md) to preview, establish or
update project conventions. On a new project it writes only the conventions
in `docs/README.md`. Every Skill still accepts a direct request. Saving a
record never requires running Init.

The [documentation rules](../../skills/engflow-common/references/documentation.md)
resolve each path and format from explicit instructions, the project guide
and existing practice, in that order. Existing projects using `specs/`
keep that directory and its index. The fallback layout is shown below.
Directories appear as records are created.

```text
docs/
  README.md                        # optional project documentation guide
  features/
    README.md                      # feature index and Current feature
    NNN-short-name/
      spec.md                      # requirements and acceptance
      design.md                    # technical decisions and guarantees
      plan.md                      # milestones and execution checkpoint
      tasks.md                     # optional detailed task record
  research/NNN-short-name.md
  feasibility/NNN-short-name.md
  poc/NNN-short-name/report.md
```

Follow [feature record ownership](../../skills/engflow-common/references/feature-records.md)
for selection, updates and cross-session continuity. Each record family has
its own numbering. Research, feasibility and PoC can serve several features
or stand alone.

Keep one source of truth per concern. Tasks stay inline in `plan.md` unless a
separate `tasks.md` has clear value. Create only requested, authorized artifacts;
previews change neither files nor navigation, and saving a document does not
grant downstream execution permission.

## Artifact contracts

The shared [terminology and identity convention](../../skills/engflow-common/references/terminology.md)
and [artifact contract](../../skills/engflow-common/references/artifact-contract.md)
define terminology, IDs and default templates for new Spec, Design and Plan
records. Use project formats when available. Preserve existing IDs and
layouts. Omit unused conditional sections. Each Skill checks its own work.
Use Converge for a separate cross-record assessment.

## Skill contracts

Keep `SKILL.md` entrypoints concise around **Purpose**, **Principles**,
**Boundaries** and **Completion**, preserving high-impact safety invariants in
the entrypoint and placing deeper methods or calibration cases in `references/`.
Read linked methods only when their conditions apply.

Specify is a single read/write-capable Skill whose read-only behavior during
explanation and discussion is prompt-governed unless the host adds tool guards.
Converge and Refactor Assess are read-only. Research investigates existing
sources without changing them and can save an explicitly requested report.

## Validation

See [validation scenarios](validation.md) for multi-turn decisions, edits,
evidence, delegation and review. Check actual file changes and tool calls.

## Migration

Replace older installed Engflow copies as a group so sibling references remain
consistent. Preserve project artifacts, stable IDs and local customizations.
Remove retired `engflow-tasks` and `engflow-clarify` entrypoints from installed
copies. Clarification and requirement refinement live in Specify; Plan owns
planned task definitions and Implement owns execution state and code review.
Preserve existing `tasks.md` and combined Spec/Design/Plan records in place.
