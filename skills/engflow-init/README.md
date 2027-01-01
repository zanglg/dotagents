# Engflow Init

Install the sibling `engflow-*` directories together. Invoke [Init](SKILL.md)
only when you want to document or revise project conventions. Every other
Skill can use a prompt or existing records without initialization.

- `$engflow-init preview only` shows the proposed conventions without writing.
- `$engflow-init` records conventions in the existing guide or
  `docs/README.md`. Running it again with the same inputs leaves files alone.
- `$engflow-init use docs/rfcs for designs and keep the existing RFC template`
  adapts the guide for future designs. Existing files stay in place.

On a new project the [defaults](../engflow-common/references/documentation.md)
group feature records under `docs/features/` alongside research, feasibility
and experiments. Only the guide is created at initialization. The first
requested record creates its own path as needed.
