# Code quality

Choose the simplest structure that preserves behavior, binding architecture
and state ownership. Follow local conventions without copying avoidable debt.
Keep a policy with its owner. Consolidate repeated decisions when independent
updates could diverge. Similar syntax alone rarely warrants an abstraction.

Judge maintainability by walking a plausible change through the code,
callers and tests. Which owners must coordinate? Where could an invariant
break? Treat size, smells and named patterns as clues. A finding needs
source evidence, a concrete burden or risk and a proportionate remedy.
Weigh migration, compatibility and regression costs against the benefit.
A material maintenance defect can exist even when all tests pass.

In Implement, correct in-scope problems as you go, verify the affected
behavior and review material edits again. Leave unrelated cleanup alone.
Escalate conflicts with binding guarantees. In read-only assessment,
recommend changes only when the evidence supports a net benefit.
