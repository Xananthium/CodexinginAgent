# Scoped failure memory

Read when recording a real failure, adapting a retrieved lesson, or reconstructing
an incident. Reuse the existing task, incident, or project memory format. A note
in that authority is usually enough; no separate registry is required.

## Record only what changes future decisions

| Part | What to retain |
| --- | --- |
| Identity and scope | Existing incident/task ID, repository, component, affected versions and conditions. |
| Source | Upstream ID and snapshot hash, or local artifact/log/test with revision and timestamp. |
| Wound | Observable failed behavior and consequence. Separate a reported upstream failure from one reproduced locally. |
| Trap | The false assumption supported by evidence; otherwise label it a hypothesis. |
| Graph binding | Concrete node/edge: caller to contract, writer to state, cache to owner, build to deployment, or another affected relation. |
| Breaker | A cheap observation, invariant, guard, or test that detects the problem before the consequential action. Name the exact action it gates. |
| Reflex | The smallest corrective response and observable acceptance criterion. |
| Verification | Result, command or observation, artifact identity, and known coverage limits. |
| Status and limits | Candidate, locally confirmed, contradicted, or superseded; counterexamples and what would invalidate the lesson. |

The fields describe useful information, not a required schema migration. Preserve
existing IDs. Merge duplicate lessons by mechanism and scope, not merely similar
wording. Do not automatically promote a project lesson into a global rule.
Reassess a lesson when its contract or lifecycle changes; link a superseding
record rather than silently rewriting an observation. Avoid storing credentials,
private user data, or full transcripts as lesson material.

## Binding a source lesson

An upstream cache warning is insufficient to justify adding TTLs everywhere.
First locate who owns the value, what ends its validity, and which readers outlive
the owner. If the current cache is request-scoped, a warning about process-global
state may not apply. If it does apply, the breaker might be a test crossing the
specific invalidation boundary; the reflex might be an existing disposal hook.
Reusing that hook is preferable to introducing a second invalidation mechanism.

Missing `circuitBreaker`, `appliesWhen`, or `graduationStatus` fields provide no
positive evidence of readiness or universality. Derive a candidate precondition
and check against the actual system. Clearly identify that derivation as local.

## Sparse or contradictory observations

Keep five things separate:

- Observation: what a named source recorded, at a time, about an identified artifact.
- Latent state: the unobserved state that could produce that observation.
- Transition: an intervention or event that may have changed the state.
- Hypothesis: a possible trajectory through those states, not a claimed cause.
- Negative evidence: absence from a source that was actually capable of detecting it.

Make a compact timeline in the existing incident record. Classify missing data as
source-blind, conditionally observable, or capable-but-negative. Name the unmet
condition for the middle case. Keep bundled interventions bundled when there is
no intermediate observation; success after several actions does not identify
which action caused it.

Choose the safe next observation that best separates plausible explanations at
low cost to state, downtime, and artifacts. Seek disconfirming evidence. Keep
multiple explanations when the evidence cannot distinguish them; do not invent
probabilities or install a statistical service for a qualitative investigation.

Example: DNS ownership, certificate provisioning, HTTP routing, and application
behavior are separate nodes. A valid CNAME alone proves none of the others. An
HTTPS 200 response establishes that request's routing and TLS result at that
time; it does not prove every recovery URL or authenticated operation works.

## Reporting and completion

Report the outcome, changed relation, and material verification limits. A new
failure record does not imply the feature is complete. A green test run does not
erase an unresolved contract. Keep local implementation, published artifact,
deployment, and live verification distinct in the task's existing status model.
