# Engflow artifact contract

Artifacts are engineering memory, not mandatory stage checkpoints. Follow
[project documentation conventions](documentation.md) first. The structural
defaults below apply to new feature records without a project schema.
Use [feature records](feature-records.md) for ownership, paths and authority,
and [terminology](terminology.md) for semantics and IDs. Preserve established
project conventions and legacy records; no automatic migration or splitting.

## Structural rules

- Required H2 headings appear in order; conditional H2 headings appear only
  when their condition holds, at their listed position. Prefer H3 or lower
  for domain detail; add H2 only for a material domain need that does not
  fit the existing sections, without replacing or reordering core headings.
- Use the corresponding template for new records. Remove placeholders and
  unused conditional sections; never fabricate information to fill a section.
  State material unknowns in required sections. Keep each current requirement
  traceable to observable acceptance; reuse exact upstream IDs where applicable.
- Cite effective upstream records rather than duplicating them. Standalone
  records may state directly supplied context; do not create missing inputs.
- Do not add routine Revision History, Changelog, per-edit version tables or
  redundant approval logs. Preserve consequential decision rationale and
  required approval evidence in the owning section. Respect mandated audit
  policies.
- Check the applicable skeleton, content, terminology, IDs and direct
  references before returning a requested preview or completing an authorized
  write. Correct only in scope. No Converge invocation is needed.
- Conversation answers are not forced into these templates. A template or
  contract never grants persistence or execution authority.

## Spec

Template: [spec.md](../../engflow-specify/assets/spec.md).

| H2 | Presence | Content |
| --- | --- | --- |
| Objective | Required | Problem and intended outcome. |
| Scope | Required | H3 In Scope; Non-Goals only for explicit exclusions; Deferred only for confirmed future work. |
| Requirements | Required | Stable IDs and observable behavior; distinguish proposals. |
| Acceptance Criteria | Required | Observable checks of current requirements; exclude deferred work. |
| Constraints | Conditional | Binding external or user constraints. |
| Dependencies | Conditional | Material dependencies. |
| Assumptions | Conditional | Material unverified premises. |
| Open Questions | Conditional | Unresolved knowledge or clarification affecting intent. |
| Open Decisions | Conditional | Material unsettled product choices. |
| Sources and Decisions | Conditional | Traceable sources and consequential adopted decisions, including required approval evidence. |

Non-Goals and Deferred are not synonyms. Internal mechanisms belong in Design
unless explicitly mandated as constraints.

## Design

Template: [design.md](../../engflow-design/assets/design.md).

| H2 | Presence | Content |
| --- | --- | --- |
| Objective and Context | Required | Outcome, effective inputs and existing system. |
| Proposed Solution | Required | Technical approach and rationale; identify open proposals. |
| Key Contracts and Details | Required | Binding guarantees, ownership, invariants and relevant failure/compatibility boundaries. |
| Deep Dives | Conditional | Material technical choices, alternatives and evidence. |
| Implementation Blueprint | Conditional | When useful for material feasibility reasoning or drift; show the minimal structure, critical paths and relevant guarantees or evidence gaps; distinguish binding, illustrative and proposed details. |
| Verification | Required | Critical behaviors and invariants to verify. |
| Assumptions | Conditional | Material unverified premises. |
| Open Questions | Conditional | Material knowledge gaps. |
| Open Decisions | Conditional | Unsettled consequential technical choices. |
| Risks | Conditional | Material unresolved risks and impact. |

## Plan

Templates: [execution-plan.md](../../engflow-plan/assets/execution-plan.md)
and [tasks.md](../../engflow-plan/assets/tasks.md).

| H2 | Presence | Content |
| --- | --- | --- |
| Objective | Required | Outcome, scope, inputs, acceptance and applicable gates. |
| Milestones | Required | IDs, outcomes, dependencies, acceptance and status/evidence. |
| Tasks | Conditional | When detail aids delivery; link the sole external task record if used. |
| Execution Checkpoint | Conditional | Observed execution, checks, blockers and next safe action once work begins. |

Keep dependent work conditional when prerequisites remain unresolved. Put
open choices and risks with affected milestones. No fabricated execution
evidence or duplicate task state. Separate task records use the same columns
and identity conventions as inline tasks.
