# sys-exec-model

Use `/sys-exec-model` to analyze or design a low-level system flow from its
actual execution model rather than its functional workflow. It is independent
of the operating system, kernel, and processor architecture.

Each execution step identifies its context, privilege and isolation domain,
separate control and data paths, and scheduling and concurrency states. The
result is a transition chain or compact table, with invariant violations,
potential costs, and explicitly marked unknowns. Missing information does not
prevent reporting the known portion of the flow.

Copy this directory into your host's skills directory. See the
[skill instructions](SKILL.md).
