# Read-only delegation

Delegate a bounded sub-question only when fresh context or parallel search adds
clear value; otherwise inspect directly.

Supply the exact question, relevant source snapshot, constraints and strict
read-only limits without assuming unshared context. Investigation helpers do not
edit files, run probes or delegate further. Return conclusions tied to file/line
evidence alongside material counterevidence and open uncertainty.

The caller owns the final conclusion: verify consequential claims against source,
recheck conclusions if code changes, and handle any explicitly requested report
writes within its own authority (strictly read-only callers such as Refactor
Assess never write files).
