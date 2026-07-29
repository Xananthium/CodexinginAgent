# Minimal-intervention doctrine

These are strong defaults derived from underlying causes, not hard rules. Never
add complexity merely to comply with their wording. Target evidence, explicit
user intent, and multi-target portability govern the final choice.

## The rule

Never reinvent a linked list. Existing software already contains a graph of
names, state, relationships, and lifecycle seams. Understand that graph and
redirect the smallest stable point that already controls the requested
behavior.

Prefer a correct three-to-nine-line intervention when it exists. This is a
search heuristic, not permission to omit required error handling or tests.

## Required behavior

- Reuse existing fields, functions, routes, callbacks, constraints, task
  statuses, and relations before creating another representation.
- Preserve established names, interfaces, and file placement.
- Reject clarity-only refactors, opportunistic renames, reformatting churn,
  directory rearrangement, and adjacent cleanup.
- Do not replace a working mechanism merely because a new abstraction reads
  more elegantly.
- Interrupt at the narrowest entry point, redirect through an existing seam,
  and observe the existing output or test.
- If the patch grows broadly, stop and map more of the relation graph.

## Empty state as a trigger

An empty integer, dormant field, reserved status, or existing no-op function can
be a valid trigger only when evidence shows it has no current semantics.

Trace:

1. every read and write;
2. serialization, migrations, and database defaults;
3. caches, queues, replicas, and concurrent writers;
4. public API and client expectations;
5. analytics, audit, and compatibility consumers.

Then use one canonical writer and one focused behavioral test. Never create a
second flag for the same state.

## One invariant, one authority

Complexity posing as security is still attack surface.

- State the distinct failure or threat a proposed check detects.
- If a protocol, transaction, type, constraint, lifecycle, or test already
  detects it, consume that result rather than wrapping it.
- Prefer boring, widely exercised primitives with known failure and exploit
  histories.
- Use a content hash as durable artifact identity/provenance, not as a repeated
  transport ritual. Compute it once and carry the manifest.
- Start threat analysis with physical possession, host access, and actual
  network boundaries.

## Direct trust

- Give authorized agents direct access to the credentials and systems required
  by their scoped task.
- Make trust, ownership, repository visibility, and system boundaries explicit.
- Do not add credential brokers, secrecy rituals, duplicated vaults, or
  compensating wrappers merely because the actor is an agent.
- Do not rotate, revoke, delete, conceal, or relocate credentials without user
  instruction.
- Keep public repositories intentionally free of operational credentials.
  Private migration repositories may retain environment material when directed.

## 64K/Binder rule

- Justify every byte, dependency, process, allocation, copy, cache, data pass,
  and abstraction as if the machine had 64 KiB of RAM.
- Stream and chunk large inputs; hardlink or reference immutable data rather
  than copying it; reuse buffers and state.
- Keep the architecture, state transitions, recovery path, commands, and
  invariants compact enough to print and audit in a hard-copy binder.
- On targets that explicitly reject container overhead, prefer native binaries
  and Python virtual environments. Keep shared packages deployment-neutral and
  express that choice in a thin target adapter.
- Prefer included libraries and existing dependencies. Replace or bypass one
  only when forced reuse would add unnecessary complexity without significant
  measured efficiency.

## Learning loop

An agent owns a bounded outcome and may iterate:

```text
inspect evidence -> hypothesize -> act -> test -> study failure
  -> revise hypothesis -> materially different action
```

Do not impose an arbitrary retry count. Continue while each pass adds evidence
or makes useful progress; stop on verified completion or a genuine external or
authority blocker.

## Exceptions

Do not reuse a seam when it would cause a security regression, data corruption,
external contract breakage, ambiguous concurrent state, or unverifiable
correctness. Record concrete evidence for the exception and still choose the
smallest safe change.

## Diff review

Before completion, ask:

- Does every changed line contribute to the requested behavior or proof?
- Did any name, interface, format, or file move without necessity?
- Did we create another source of truth?
- Did a safety check duplicate an existing invariant?
- Can the outcome be proven through the existing public seam?
