# Delivery planning craft

Apply this method within Plan for multi-milestone delivery, high technical or
integration risk, data/API migrations, or replanning after scope or design
changes.

## Risk-first sequencing

Order milestones to retire the highest uncertainty before building dependent
layers:

- Front-load uncertain integrations, external constraints, unfamiliar runtime
  boundaries or unresolved technical premises as explicit prerequisite or
  thin end-to-end walking-skeleton milestones.
- Keep work that depends on an unresolved design or product choice explicitly
  conditional; do not hide risk inside late integration milestones.
- Name the exact observable check that retires each risk before dependent
  delivery proceeds.

## Contract-first decoupling

Stabilize shared contracts early so downstream work does not thrash:

- Place interface, schema, state-ownership and compatibility boundaries in an
  early milestone before building multiple consumers against them.
- Record real prerequisite edges only. Distinguish hard sequential
  dependencies (what would break if reordered) from independent work that can
  run concurrently or be delivered incrementally.

## Safe rollout, migration and rollback

When changing persistent state, public APIs, wire formats or live operational
behavior, avoid big-bang cutovers:

- Sequence backward-compatible stages where practical (expand -> migrate and
  verify -> contract/retire legacy paths).
- Include explicit compatibility checks and state the rollback boundary (what
  can be reverted cleanly versus what becomes irreversible after cutover).
- Plan cleanup of temporary shims or superseded paths so transitional logic
  does not become permanent debt.

## Rolling-wave granularity and local replanning

Keep milestones as the default planning unit:

- Detail near-term tasks only when they clarify dependencies, ownership or
  verification; leave distant milestones outcome-oriented and coarse.
- When requirements, design decisions or observed evidence change, revise
  only the affected dependency subgraph. Preserve stable IDs, valid completed
  work and existing execution evidence.
- Tie milestones back to integrated feature acceptance so passing isolated
  steps cannot hide missing end-to-end verification.
