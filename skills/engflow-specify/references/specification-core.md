# Specification changes

Check [interaction guidance](interaction.md) and
[write authority](../SKILL.md#boundaries). Make the smallest complete
change in meaning. Preserve unaffected requirements, IDs and approval history.

Specify observable behavior for users and callers. Leave implementation
choices to Design unless the user mandates an external constraint.
[Investigate](../../engflow-research/references/research-core.md)
current behavior when material. Only confirmed behavior becomes a requirement.
Use [deliberation](../../engflow-common/references/decision-core.md) for
consequential choices. Describe unresolved runtime checks without running them.

Update dependent requirements, exclusions, constraints and acceptance
together. Remove contradictions and cover normal and failure paths. Flag
downstream Design or Plan changes without editing those records.

For substantial Specs or substantive revisions, follow
[independent validation and revision re-check](interaction.md#independent-validation-and-revision-re-check).
