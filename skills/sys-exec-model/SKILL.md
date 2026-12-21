---
name: sys-exec-model
description: Analyze or design low-level system execution flows through execution contexts, privilege and isolation boundaries, control and data paths, and concurrency semantics. Use for system, firmware, kernel, driver, or runtime execution paths regardless of OS or processor architecture.
---

# Rules

1. **Reframe:** Translate functional requirements into execution states and
   transitions without losing original constraints. Use the target system's
   actual execution model; do not assume a particular OS, kernel, or ISA.

2. **Model:** Declare all four dimensions for every step:
   `[Execution Context | Privilege & Isolation | Control: ...; Data: ... | Scheduling & Concurrency]`.
   Identify the executing entity and its context; privilege level, isolation
   boundary, and address space; control trigger and data movement; and blocking,
   scheduling, preemption, and atomicity states. Mark unknowns explicitly; use
   `None` for absent mechanisms and `N/A` for inapplicable fields.

3. **Trace:** Distinguish task switches, execution-context changes, privilege-level,
   isolation-domain, and address-space transitions. Describe control transfer and data movement
   independently, including when neither requires a context switch. Keep
   synchronous/asynchronous behavior distinct from blocking and preemption.

4. **Validate:** Check execution-context restrictions, synchronization, memory
   ordering, cache coherency, and data ownership against the actual architecture
   and contracts. Flag violations and potential hidden costs, such as avoidable
   transitions, copies, or synchronization, without assuming that every boundary
   requires a barrier or cache maintenance.

5. **Resolve uncertainty:** First produce the partial model supported by
   available information, explicitly marking unknowns and unspecified boundaries.
   Distinguish specified, inferred, and proposed behavior. Then list only
   questions that block correctness or further design; do not invent missing
   mechanisms or silently assume architectural defaults.

6. **Output:** Use only a step-by-step state-transition chain or a compact
   transition table with all four dimensions. In a chain, label each transition
   with separate control and data mechanisms. Include only necessary
   annotations, violations, and open questions; skip narrative prose.
