# Engflow Feasibility

[SKILL.md](SKILL.md) defines the assessment contract. Start with an idea and
the constraints that matter. No feature record or prior Skill is required.

- "$engflow-feasibility Can we add offline edits without changing the server
  API or losing concurrent updates? Use existing evidence only."
- "$engflow-feasibility Reassess offline edits using these conflict traces.
  Explain which routes survive and whether the recommendation changes."
- "$engflow-feasibility Assess alarm delivery on our deployed boards.
  Maintain one assessment as I supply more information. No experiments."
- "$engflow-feasibility Resume 001. Revisit T2 using the new PoC and update
  the assessment. Firmware upgrades are now excluded."

The agent investigates accessible facts itself and keeps working on independent
questions when one route is blocked. It brings you consequential choices,
missing private inputs and requests for necessary permissions.

By default a new saved assessment lives at
`docs/feasibility/NNN-short-name.md`. Keep related questions in that document
as stable topics. Ask to split a topic when it merits independent investigation.
On [resumption](references/continuity.md), the agent checks relevant evidence
and revisits affected paths. Request an update to persist changes unless an
existing maintenance grant covers them.

Expect a technical verdict and a separate recommendation about further work.
A feature can be feasible yet too costly to pursue now. Findings stay in the
conversation unless you request a [saved assessment](references/records.md).
Explicitly authorize any runtime check with its scope and budget.

Use [Research](../engflow-research/README.md) for a question about current
behavior, [PoC](../engflow-poc/README.md) for an individual experiment and
[Design](../engflow-design/README.md) to develop a solution.
