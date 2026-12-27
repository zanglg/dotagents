---
name: sys-exec-model
description: Trace or design low-level execution paths across scheduling, privilege, isolation, control and data boundaries in systems, firmware, kernels, drivers and runtimes.
---

# Execution paths

Map requirements to states and transitions in the target system. Preserve
constraints and avoid assuming an OS, kernel or ISA.

## Model each step

`[Execution Context | Privilege & Isolation | Control: ...; Data: ... | Scheduling & Concurrency]`

Identify the executing entity and context, privilege level, isolation domain,
address space, control trigger, data movement, blocking, scheduling,
preemption and atomicity. Distinguish task switches from changes in context,
privilege, isolation or address space. Trace control and data independently,
including transfers without context switches. Treat synchrony, blocking
and preemption as separate properties.

## Check the path

Verify context restrictions, synchronization, memory ordering, cache
coherency and ownership against actual contracts. Flag violations and
avoidable costs such as transitions, copies and synchronization. Require
barriers or cache maintenance only where justified by the architecture.

## Output

Return only a transition chain or compact table with all four dimensions.
Label control and data separately on each transition. Distinguish specified,
inferred and proposed behavior. Show the supported partial path, marking
unknowns explicitly. Use `None` for absent mechanisms and `N/A` for
inapplicable fields. Limit annotations to essential context, violations,
costs and questions blocking correctness or further design.
