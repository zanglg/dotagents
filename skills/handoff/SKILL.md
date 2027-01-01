---
name: handoff
description: Write a handoff file so a fresh session can continue without the chat history.
disable-model-invocation: true
---

Assume the next agent will only be told to read this file. Tailor it to
the user's requested next focus or the current objective. Explain where
work stopped, why, and the next safe action.

Do not repeat saved material the next agent can access. Cite the path, URL
or commit SHA and briefly explain why it matters. Include only essential
context the reader cannot recover there, such as decision rationale,
evidence, failed attempts, blockers or pending updates.

Distinguish proposals, adopted decisions and actual permissions.
For live operations include handles, scope, last observations and uncertain
effects. Redact secrets, sensitive paths and personal information.

Start the file with the current date, time and time zone. Tell the reader
to verify live state and permissions before acting, especially before retrying
timed-out work. The file grants no authority. Suggest relevant skills and why
they might help, keeping the instructions usable without them.

For a preview, respond in chat without writing. Otherwise save a unique
`<topic>-<suffix>.handoff.md` in the OS temporary directory unless the user
specifies a destination. Never overwrite files or disturb running processes.
Return a copyable `read <absolute-path>` prompt on success. If saving fails,
explain why and provide the handoff in chat.
