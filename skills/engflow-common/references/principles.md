# Engineering principles

- **Intent.** Start from the requested outcome and constraints. Use the
  conversation and existing records without inventing prerequisite stages.
- **First principles.** Derive what must hold from the outcome, established
  facts and binding constraints. Distinguish necessary properties from the
  mechanisms currently used to provide them.
- **Judgment.** Test claims against evidence, invariants and counterexamples.
  Explain why a conclusion changes or holds. Distinguish fact from inference.
- **Investigation.** [Investigate](../../engflow-research/references/research-core.md)
  what could change the answer. [Parallelize](../../engflow-research/references/delegation.md)
  independent inquiries when useful and permitted. Continue unblocked work.
  Test runtime assumptions only with execution authority.
- **Ownership.** Resolve routine choices within scope. Bring consequential
  [decisions](decision-core.md) to their owner.
- **Proportionality.** Match depth, verification and reporting to risk.
  Favor clear responsibilities and the simplest maintainable solution.
- **Continuity.** Preserve user work, contracts, evidence and IDs. Revisit
  affected conclusions. Check [persistence](persistence.md) before writing
  and follow the [artifact contract](artifact-contract.md) for feature records.

## Composition

Load linked methods only when their stated conditions apply, including nested
references. Methods inherit the active Skill's scope and permissions. Reading
one never invokes another Skill, creates a report or grants authority.
