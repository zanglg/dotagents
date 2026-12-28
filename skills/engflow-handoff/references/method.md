# Handoff method

Prepare, persist or resume cross-session context safely within current
permissions.

## Prepare

State the next objective and stopping point, linking accessible project files
by purpose instead of copying them. Record only unpersisted context: settled
decisions, constraints, rejected dead ends, blockers, open questions and
accepted changes still awaiting file updates (naming target paths and owners).

For any live command, worker or migration, record its handle, environment,
write scope, last observed status and uncertain side effects without stopping
or taking over the process.

## Save and present

Apply [persistence guidance](../../engflow-common/references/persistence.md)
to distinguish adopted changes awaiting a write from proposals still under
discussion. On an explicit save request without a custom path, write to OS temporary
storage (`TMPDIR`, `/tmp`, or `TEMP` on Windows) as
`handoff-YYYY-MM-DD-<project>-<topic-slug>-<unique-suffix>.md` (using `general`
when projectless, pure ASCII, no secrets or overwrites). Include only populated
sections -- objective, read-first sources, unrecoverable context, live
operations, blockers/pending updates, next safe action and a copy-ready resume
prompt -- and report the saved path concisely. Previews stay in conversation;
if writing fails, output the handoff directly.

## Resume

Read the handoff alongside current project files, `git status` and active
permissions so stale notes or proposals never override live state. Before
editing overlapping targets or retrying timed-out commands, check whether prior
background processes have actually finished (PIDs can be reused and timeouts do
not prove termination); pause conflicting actions while continuing unrelated
safe work.
