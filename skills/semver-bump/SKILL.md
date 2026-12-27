---
name: semver-bump
description: Recommend a SemVer version from unreleased changes and apply confirmed version metadata and release notes.
---

# SemVer Bump

## Establish the baseline

Start read-only. Inspect project instructions, versioning policy, local
history and diffs. Identify the release baseline, intended changes,
authoritative version, synchronized fields and changelog format. Preserve
local work. Never stash, reset or clean it automatically.

Ask before proceeding if conventions conflict, the baseline is unclear or
the project uses a different version scheme. Do not assume branches, paths
or tag formats.

## Recommend a version

Choose the highest level required by the public impact of the release.

| Level | Reason | Result from X.Y.Z |
| --- | --- | --- |
| major | Incompatible public behavior or contract | (X+1).0.0 |
| minor | Backward-compatible new capability | X.(Y+1).0 |
| patch | Backward-compatible fix | X.Y.(Z+1) |

Check breaking markers, `feat` and `fix` against actual changes. Account for
reverts. Recommend no bump for an empty change set or maintenance and
documentation changes that leave released behavior unchanged, unless project
policy requires one.

Follow project rules for breaking changes during `0.x`, prereleases and
build metadata. Ask for the intended transition if unclear.

Report the current version, baseline, recommended level and next version
with a short rationale. Clarify unresolved evidence before recommending.

## Apply only after confirmation

Once the user confirms the target version and authorizes edits:

1. Recheck the release baseline and affected files for changes.
2. Update the authoritative version and required synchronized fields,
   preserving formatting and unrelated content.
3. Update existing release notes for the intended changes using the project's
   changelog and date conventions. Do not invent either.
4. Validate SemVer syntax, field agreement and release notes. Run relevant
   project checks and review the diff.
5. Report the old and new versions, files changed and verification results.

Remote fetches, commits, branch integration, tags, pushes and publication
require separate requests under the project's workflow.
