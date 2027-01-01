# PoC record convention

Return experiment evidence to the active caller or conversation by default;
persist a durable report only on an explicit save request (distinct from
temporary files needed to run an authorized probe). Apply
[persistence guidance](../../engflow-common/references/persistence.md)
to observed results. Keep a failed setup distinct from a refuted premise.

Follow the [project documentation conventions](../../engflow-common/references/documentation.md)
for paths, numbering and format. Include `code/` only when runnable inputs
add reproducibility value.

Keep only the inputs, commands, environment details, failed trials and
observations needed to reproduce and interpret the result, following the
[shared experiment method](experiment-core.md) for cleanup and live-process
safety.
