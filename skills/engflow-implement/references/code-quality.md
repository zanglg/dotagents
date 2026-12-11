# Code quality method

Build maintainability into the implementation, not into a separate cleanup
stage. Apply these judgments to the changed scope during coding and review;
use the same criteria to assess existing code when requested. Preserve effective
behavior, binding architecture, project conventions and caller authority.
Scale inspection to change size and risk.

## Choose the simplest sufficient structure

Start from real requirements, affected callers and existing code. Trace the
normal and important failure paths; make decisions at the boundary that owns
them. Prefer direct, idiomatic code that expresses domain intent.

- **Readability and control flow:** Use precise domain names and explicit
  inputs, outputs and side effects. Keep related logic together; simplify
  avoidable branches and nesting. Comments explain non-obvious rationale and
  constraints, not what clear code already says.
- **Cohesion and encapsulation:** Group responsibilities that change for the
  same reason. Keep implementation details private; place policies with their
  natural owner and keep infrastructure concerns out of domain decisions where
  that separation serves the design.
- **Coupling and dependency direction:** Preserve binding boundaries. Prefer
  narrow, meaningful interfaces; avoid passing irrelevant context, leaking
  internals, introducing cycles or scattering one decision across layers.
- **State and errors:** Give mutable state and invariants explicit owners.
  Avoid redundant sources of truth, invalid state combinations and implicit
  call-order dependencies. Make failure handling and resource lifetimes clear;
  do not conceal failures to simplify callers or pass tests.
- **Duplication and abstraction:** Consolidate repeated knowledge or policy
  where one owner prevents divergence. Similar syntax alone does not justify
  a shared abstraction. Introduce interfaces, helpers or layers when they
  isolate a real variation, responsibility or dependency, not merely to follow
  a named pattern or anticipate hypothetical requirements.
- **Testability:** Make important behavior directly observable at meaningful
  boundaries. Prefer focused behavior tests over tests coupled to private
  implementation details; do not mock away the logic under test.

Clean Architecture, SOLID and other named patterns are tools for judgment, not
mandatory class, directory or layer layouts. Line count, parameter count,
complexity scores and code smells are investigation cues, not defect thresholds.
A longer coherent function can be clearer than fragmented forwarding helpers.

## Refine while implementing

Evaluate the changed code as it takes shape. Reuse suitable existing
abstractions; do not copy avoidable debt simply because it exists nearby.
Prefer the smallest change that leaves the affected behavior and structure
coherent, rather than the smallest textual patch or a broad rewrite.

Refactor within scope when it materially improves clarity, cohesion or
maintenance risk. Preserve public contracts, state ownership and observable
behavior except for authorized changes. Keep unrelated cleanup and speculative
redesign out of the diff; escalate consequential binding-design conflicts
rather than silently changing them. Run targeted checks after material
refinements and verify the integrated result.

## Assess concrete maintenance impact

Inspect the diff or target with relevant callers, contracts and tests. Ask
what a plausible change to an existing policy, interface or invariant would
require: how many independent owners must agree, what must be understood, and
where could changes diverge? Support a finding with source evidence, a specific
maintenance burden or failure risk and a proportionate improvement. Consider
counterevidence, migration cost, regression risk and external consumers.

Examples:

- Two changed paths repeat one authorization policy. A future rule change must
  update both consistently. A shared policy with explicit inputs can eliminate
  the demonstrated divergence risk; verify both paths and preserve their
  different orchestration where appropriate.
- A changed operation adds several forwarding wrappers that neither isolate a
  dependency nor own a meaningful decision. If they make a specific change
  harder to trace, collapse the unnecessary indirection while preserving the
  real boundary and its tests.
- A linear parser follows a grammar directly. Splitting it solely because of
  length adds navigation without reducing responsibility or risk. Keep it
  intact absent concrete benefit.

A maintainability defect need not already cause incorrect runtime behavior.
Do not report cosmetic preference, hypothetical extensibility or unrelated
existing debt as a defect of the change. In Implement, resolve material
in-scope findings, re-verify affected behavior and re-review material edits;
report real blockers rather than claiming completion. In read-only assessment,
recommend only improvements with a credible net benefit and do not edit.
