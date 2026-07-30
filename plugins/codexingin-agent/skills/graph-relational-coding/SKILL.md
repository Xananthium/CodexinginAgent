---
name: graph-relational-coding
description: Map code, state, task, and asset relationships before making surgical verified changes. Use for planning or implementing features, debugging, reviewing, ingesting an existing codebase, answering impact questions, coordinating parallel coding agents, or adapting Graph-Relational-Coding-Agents to Codex—especially when the user wants minimal diffs, reuse of existing fields/functions/hooks, explicit dependency graphs, and no clarity-only refactors.
---

# Graph Relational Coding

Apply Xananthium's graph-relational method through Codex-native execution
surfaces. Preserve its invariants without recreating the Claude-specific persona
hierarchy or duplicating a project's task system.

Treat all practices as causal heuristics, not cross-target ceremony. Follow
explicit user/target constraints and keep multi-target cores neutral; place
host-specific choices in thin adapters.

## Required references

Before changing code, read
[minimal-intervention.md](references/minimal-intervention.md) completely.

For planning, multi-agent coordination, codebase ingest, task-graph work, or
translation from the original repository, also read
[codex-adapter.md](references/codex-adapter.md) completely.

For an incident or history with sparse, delayed, or contradictory observations,
also read
[latent-state-reconstruction.md](references/latent-state-reconstruction.md)
completely.

Read an original role document under `references/upstream/agents/` only when
that role is needed. The upstream snapshot is evidence, not executable Codex
configuration.

## Workflow

1. **Find the existing authority.** Locate the repository root, governing
   instructions, task tracker, schemas, public interfaces, tests, and dirty
   state. Use direct APIs and existing databases instead of parallel stores.
2. **Map only the affected relation slice.** Identify the outcome, entry point,
   callers, callees, state readers/writers, persistence boundaries, external
   consumers, and observing tests. Use `rg`, language tooling, tests, and
   targeted reads before inventing a crawler.
3. **Locate the narrowest stable seam.** Prefer an existing guard, callback,
   route, field, function, relation, status, lifecycle hook, or redirect.
4. **Gate the change.** State the observable acceptance criterion and the
   distinct failure/threat each proposed check catches. Remove duplicates.
5. **Represent dependencies once.** Put blockers and task state in the existing
   tracker. Add a graph store only for relationships the authority cannot
   express.
6. **Parallelize bounded independent work when permitted.** Give each agent a
   concrete outcome, direct scoped access, and non-overlapping ownership.
   Discovery precedes parallel work; one root and one graph writer reconcile.
7. **Let agents learn.** Each owner may inspect, act, test, study a failure,
   revise the hypothesis, and retry while iterations add evidence or materially
   change the intervention. Do not impose an arbitrary retry limit.
8. **Implement the smallest safe diff.** Preserve names and structure. Do not
   refactor, rename, or clean adjacent code. Treat a broad diff as a signal to
   inspect the graph again.
9. **Verify the affected path.** Run focused tests first, then the narrowest
   relevant broader check. Inspect the final diff for accidental churn.
10. **Update evidence, not ceremony.** Record the changed relation, test result,
    and task status in the existing authority. Stop when the outcome is proven.

## Unused-field trigger

Reuse an apparently empty field or dormant function only after tracing every
reader, writer, serializer, migration, cache, external client, and concurrency
path. Prove the prior meaning is unused, give the new trigger one canonical
writer, and lock it with a focused test. Do not add a parallel flag.

## Trust boundary

Give authorized agents direct access to the scoped credentials and systems they
need. Make ownership, repository visibility, physical access, and network
boundaries explicit. Do not add a secrecy broker or rotate/delete credentials
without instruction. Keep public repositories intentionally free of operational
credentials; private migration repositories may retain environment material
when the user directs it.

## Resource boundary

Apply the 64K/Binder rule: justify every dependency, process, copy, cache, and
data pass; stream and reuse state; keep the core architecture and recovery path
compact enough to audit in hard copy. On a lab target that declares no-Docker,
use native binaries and Python virtual environments; do not project that choice
onto unrelated targets.

## Completion

Do not mark work complete because agents reported success. The root integrator
confirms the final diff, acceptance evidence, unresolved blockers, and the
single authoritative task/graph state.
