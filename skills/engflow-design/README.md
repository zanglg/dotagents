# Engflow Design

[Design](SKILL.md) explains how a feature should work and which guarantees
implementation must preserve. Start from a request, an existing Spec or a
question about an earlier decision.

- "Sketch a retry strategy and walk through timeout and recovery. Preview only."
- "Compare polling and callbacks for these callers. Which assumptions need testing?"
- "Update only the concurrency strategy. Preserve the public interface."

The [design method](references/design-core.md) traces critical paths when
integration is uncertain. A blueprint can expose gaps without prescribing
class names or file layouts. The agent checks [evidence](references/design-core.md#evidence-and-readiness)
and explains the impact of reopening a decision. Experiments require separate
authorization.

Previews stay in conversation. Authorized updates follow
[feature records](../engflow-common/references/feature-records.md).
For a new Design without a project format, use the [template](assets/design.md)
under the [artifact contract](../engflow-common/references/artifact-contract.md).
