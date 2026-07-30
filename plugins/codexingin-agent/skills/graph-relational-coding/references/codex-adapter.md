# Codex adapter for Graph-Relational Coding Agents

## Purpose

Preserve the upstream graph-relational invariants while using Codex-native
instructions, collaboration tools, and the target project's existing state
authorities.

The original files under `upstream/` remain verbatim. Do not mass-rewrite them
to replace tool names or model labels.

## Translation map

| Upstream concept | Codex-native seam |
| --- | --- |
| `CLAUDE.md` orchestrator prompt | Global/repository `AGENTS.md` plus this skill |
| Claude `Task(...)` | Bounded Codex sub-agent task when delegation is permitted |
| `AskUserQuestion` | Ask only for a genuinely blocking decision |
| `Read`, `Glob`, `Grep` | Targeted filesystem reads and `rg` |
| `Bash` | Platform shell with one-shell safety |
| Model-specific role labels | Inherit the current model unless explicitly overridden |
| Database Agent as sole writer | One designated graph writer through the existing API |
| SQLite task database | Existing task system when it supports status/blockers/wakeups |
| Blueprint graph | Existing symbol/index graph, or a distinct minimal relation store |

The Codex root may inspect, implement, test, and integrate. Do not inherit the
upstream rule that the orchestrator never touches code: Codex's root remains
accountable for the actual result.

## Execution shape

```text
serial discovery
  -> dependency and ownership cut
    -> parallel bounded research/extraction/experiments
      -> serial root reconciliation
        -> focused verification
          -> authoritative status/graph update
```

Parallel tasks receive direct scoped tools, files, APIs, credentials, and
compute. Each must have a concrete output, non-overlapping ownership, and an
observable verification responsibility. Agents may iterate within that boundary
until success or a genuine blocker. Use follow-ups instead of spawning
duplicates.

## Role routing

Read only the upstream role needed:

| Need | Reference | Codex adaptation |
| --- | --- | --- |
| Requirements/experience | `upstream/agents/project-manager.md` | Root gathers only material missing decisions |
| Efficiency preflight | `upstream/agents/karla-fant.md` | Bounded review before architecture |
| Architecture/research gate | `upstream/agents/architecture-ned.md` | Root owns decisions; research can be parallel |
| Sparse observations/causal history | `latent-state-reconstruction.md` | Independent evidence slices; one root reconciles trajectories |
| Dependency tasks | `upstream/agents/task-creator.md` | Existing task API with explicit blockers |
| Symbol/relation ingest | `upstream/agents/blueprint-agent.md` | Targeted incremental ingest |
| State persistence | `upstream/agents/database-manager.md`, `database-agent.md` | One authority and one writer |
| Task lifecycle | `upstream/agents/junior-dev.md` | One bounded owner through QA |
| Implementation | `upstream/agents/senior-dev.md` | Smallest production-ready diff |
| QA | `upstream/agents/qa-dev.md` | Independent acceptance/security checks |
| Documentation | `upstream/agents/doc-agent.md` | Only durable changed signatures/relations |
| Current research | `upstream/agents/research-agent.md` | Primary sources and actionable findings |

## Existing-authority rule

Before creating `agentic.db`, inspect whether the project already has issue IDs,
task status, blockers, dependencies, heartbeats, a symbol index, a code graph,
database catalogs, service APIs, or CI checks that express the needed fact.

If those exist, extend or query them. Do not duplicate them in SQLite.

For Paperclip, use its issue API and blocker relations for orchestration. Keep a
separate map/code asset graph only for domain relationships that issues cannot
represent. Key those relations by issue ID; never mirror issue status,
assignment, blockers, or wakeups into the graph store.

Consume ready/wakeup events from the task authority, claim work with its
conditional or atomic assignment seam, and return completed/blocked transitions
through that same authority. Verify a dependency fixture with concurrent claims:
one owner wins, blocked work never dispatches, and completing a prerequisite
wakes each dependent exactly once.

## Incremental ingest

1. Start from the requested behavior or symbol.
2. Query the current graph/index first.
3. Read only directly connected files needed to validate it.
4. Add/update nodes and edges only for changed or newly discovered relations.
5. Keep canonical source names; never rename to normalize the graph.

Reuse relation types before adding one:

```text
calls
imports
reads
writes
persists_to
handles_route
emits
subscribes_to
blocks
derived_from
validated_by
```

## Reconciliation

The root integrator reviews agent artifacts and the final diff, resolves
conflicts against source/tests, applies the narrowest coherent change, runs
focused acceptance checks, and updates the task system/graph once. Agent success
messages are inputs, not completion proof.
