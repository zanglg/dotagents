# Engflow Specify

[SKILL.md](SKILL.md) is the authoritative contract.

Use Specify to explain a requirement, explore alternatives or revise behavior
and acceptance together.

Examples:
- "Create a Spec from this discussion."
- "What does REQ-012 mean? Give me an example."
- "I think this permission rule is wrong. Let's discuss alternatives."
- "Add Google OAuth as a secondary login method and update the Spec."
- "That's not what I meant; users can only export their own data."

Explanation and discussion are read-only. During ongoing maintenance, the
agent checks proposed changes against callers and acceptance criteria and
waits for material choices to be settled before updating the Spec. A one-time
save ends when fulfilled. Clear requests to create or change the
Spec can proceed without a redundant confirmation. Ambiguous intent is clarified
before writing. Material Spec creation and revisions receive a proportionate
quality check; an independent reviewer is used when the host supports subagents.

Preserve existing formats and IDs. For a new Spec without a project format,
use the [Spec template](assets/spec.md) under the
[artifact contract](../engflow-common/references/artifact-contract.md).
A saved Spec grants no downstream permissions.
