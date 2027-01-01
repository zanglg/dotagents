# handoff

Copy this folder into your host's skills directory and explicitly invoke
the [skill](SKILL.md). It works without Engflow. The receiving session
needs access to the file and any relevant sources. It needs no installed
skills.

| Request | Result |
| --- | --- |
| `$handoff` | Save the current context to a unique temporary file. |
| `$handoff focus on the failed migration` | Prioritize evidence, prior attempts and safe next steps for that issue. |
| `$handoff preview only` | Show the handoff in chat without writing a file. |

Paste the returned prompt into a new session, for example
`read /tmp/migration-a7c2.handoff.md`. The file tells the reader what
to check before continuing. Reading it does not authorize new actions.

The handoff points to accessible records instead of copying them. For
example, if a saved test report shows a migration failure, the handoff
links to the report and explains any follow-up attempts missing from it.

Temporary files may expire or be inaccessible on another machine. Specify
a private, accessible destination when needed. If moving from
`engflow-handoff`, switch to `$handoff` and use `preview only` for the
previous chat-only default. Preserve any local customizations.

Inspired by [Matt Pocock's handoff](https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md).
