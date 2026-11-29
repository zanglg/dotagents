# Git change scope

Match the diff surface to the user's intent, pin references to commit SHAs, and
state what local work is included or excluded without altering repository state.

## Working tree versus committed snapshots

- Distinguish unstaged, staged and full `HEAD` working changes. When reviewing
  staged changes specifically, inspect index content (`git show :path`) rather
  than a potentially diverged working file, and disclose unresolved conflicts.
- Include untracked files from `git status --short` when in scope, reading them
  directly rather than staging them just to manufacture a diff; skip unrelated
  secrets or private local files.
- For branch or PR changes, prefer merge-base comparison (`git diff <base>...<head>`)
  over tip-to-tip diffing, clarify merge-parent ambiguity on merge commits, and
  keep local uncommitted edits separate unless explicitly requested.
- Use read-only access for remote refs; never `git fetch`, post comments or
  merge as a side effect of review.

## Moving targets and evidence freshness

Pause edits while reviewing an active implementation, or record the exact
snapshot inspected and recheck touched lines before reporting. Tie test results
strictly to the source tree and conditions they actually ran against -- a
passing check on `HEAD` does not cover subsequent working-tree edits.
