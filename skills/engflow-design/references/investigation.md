# Evidence methods within Design

When Design faces an empirical uncertainty, reuse the group's shared methods
within current permissions:

- [Source investigation](../../engflow-research/references/research-core.md)
  for read-only code and specification evidence, counterevidence and
  version/scope limits.
- [Bounded experiments](../../engflow-poc/references/experiment-core.md) when
  resolving a premise requires runtime observation and execution permission has
  been granted (a design-only or preview request does not authorize running
  probes).

Keep helpers read-only and run any authorized mutating probe through a single
writer, checking that spawned processes have quiesced before resuming edits.
Verify consequential findings against source, fold conclusions and their
conditions directly into `design.md` or the conversation rather than copying
raw logs, and flag any upstream or downstream records that need alignment.
