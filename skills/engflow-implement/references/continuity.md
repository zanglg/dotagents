# Execution continuity

Maintain one living checkpoint (normally `plan.md`) for substantial,
multi-milestone or cross-session work, following the
[shared feature-record convention](../../engflow-common/references/feature-records.md)
for record ownership, paths and task authority.

## Checkpoints

Apply [persistence guidance](../../engflow-common/references/persistence.md)
to existing authorized records. Keep unresolved proposals separate from
execution facts. Update the checkpoint after verified milestones or before
pausing. Record only what a fresh session needs to continue safely.

- Objective, scope, non-goals and active authority/approval boundaries.
- Effective Spec, Design and contract paths (or essential request context when
  no stage files exist, without creating placeholder documents).
- Completed, partial and next milestones, actual commands/results, review
  status and failed approaches that rule out dead ends.
- Blockers, pending decisions, and any live write-capable background processes
  (handle, scope, last observed status and uncertain side effects).

Keep planned, implemented and verified states distinct; a checked box without
command evidence is not verification.

## Safe resumption

1. Reconcile the checkpoint against the live repository (`HEAD`, staged,
   unstaged and untracked files, plus any active background processes) before
   editing.
2. Preserve existing user changes -- never reset, clean or stash them to match
   an older checkpoint.
3. If a prior write-capable command timed out or lost its handle, verify its
   liveness and side effects before retrying or writing to overlapping targets;
   continue independent safe work meanwhile.
4. Resume from the earliest ready, unblocked step without repeating valid
   verified work or treating generic continuation as approval for material
   scope or contract changes.
