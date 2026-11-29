# Decision narrowing

Apply this method when an open product choice could materially change behavior,
scope, constraints or acceptance. Use [interaction guidance](interaction.md)
for intent judgment and [Specify boundaries](../SKILL.md#boundaries) for write
authority.

## Sequence consequential choices

1. **Separate facts from choices:** Look up existing system behavior with the
   [source-investigation method](../../engflow-research/references/research-core.md)
   instead of asking the user to rediscover codebase facts. Treat current code
   behavior as an observation, not an automatic future requirement.
2. **Resolve prerequisites first:** Start with the open choice that most shapes
   scope, user-visible behavior or rework cost, using a concrete scenario to
   make the alternatives tangible. For example, settle whether older board
   revisions remain in scope before asking about per-board recovery budgets; if
   support policy already settles scope, ask only the live behavioral choice
   (such as queueing requests during resume versus returning retryable errors).
3. **Recommend and adapt:** Explain why the choice matters, give a grounded
   recommendation with its tradeoff, and update remaining questions as answers
   settle. Group independent questions only when doing so reduces back-and-forth.

## Stop at actionable clarity

Stop questioning once remaining unknowns no longer change the next authorized
step, the user pauses, or progress hits an external evidence/access blocker.
Leave dependent items explicitly conditional and summarize only load-bearing
decisions with affected requirement IDs when pausing; never create a separate
decision ledger file.
