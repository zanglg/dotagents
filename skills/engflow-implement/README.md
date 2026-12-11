# Engflow Implement

[SKILL.md](SKILL.md) is the authoritative contract.

Implement turns a clear request, Spec or plan into correct, maintainable, verified code, honoring
existing decisions and effective binding Design contracts when present.
Illustrative design blueprints guide the work without requiring exact class or
file layouts. Simple features and fixes need no separate Design or Plan and
no previous Skill invocation. Important unresolved design questions still need
resolution; the absence of an optional document is not itself such a question.

Examples:
- "Review this branch against main. Report prioritized findings without
  modifying files."
- "Implement this plan, run the relevant tests and review the change."
- "Implement this simple Spec directly using the project's existing patterns."
- "Resume the work without disturbing my uncommitted changes."
- "The current data model is not working; explain the evidence and ask me before
  changing the technical direction."

Apply the [code-quality method](references/code-quality.md) throughout coding
and review; passing tests alone does not establish maintainability. Fix material
in-scope quality defects without imposing a particular architecture or expanding
scope.

Use [execution craft](references/execution-core.md) for repo calibration,
root-cause debugging and verification integrity; use the
[review method](references/review-core.md) and [Git scope guidance](references/scope.md)
for code review. For substantial or resumed work, see
[execution continuity](references/continuity.md).
