# Latent-state reconstruction

Use this pattern when logs, snapshots, symptoms, and interventions reveal only
partial projections of a changing system. A 2D MRI slice constrains a body; it
does not by itself identify the full body or what changed between slices.

## Model the history

Keep five things distinct:

- **Observation** `y_t`: what a source actually recorded at time `t`.
- **Latent state** `z_t`: the hidden hardware, software, data, or scene state
  that could have produced the observation.
- **Transition** `u_t`: an action or event that may have changed the state.
- **Hypothesis** `H`: a possible state trajectory, not merely a cause label.
- **Negative evidence**: a measurement that was capable of seeing a fact and
  did not; absence from a blind or unavailable source is not negative evidence.

Classify an absent fact as source-blind, conditionally observable, or
capable-but-negative. State the unmet condition for the middle case.

A factor-graph or Bayesian-smoother view is enough:

```text
P(z_0:T | y_0:T, u_1:T)
  proportional to
  P(z_0) product_t P(y_t | z_t) product_t P(z_t | z_t-1, u_t)
```

Use the math to discipline claims, not to manufacture probabilities. Leave
weights qualitative when the likelihoods are unknown.

## Evidence loop

1. Preserve raw evidence in its existing authority. Make one ordered view with
   timestamp, source, exact observation, collection capability, confidence, and
   whether the statement is observed, inferred, or causal.
2. Draw the smallest one-way timeline and relation slice. A before snapshot and
   an after snapshot do not prove which intervening event caused the change.
   Keep multiple actions as one bundled transition when no observation exists
   between them; do not award the result to a convenient member of the bundle.
3. Build a few candidate trajectories that explain every confirmed observation.
   Keep multiple posterior modes when different trajectories remain
   observationally equivalent. Define device, process, artifact, and topology
   identities before joining observations that use similar labels.
4. Seek disconfirming evidence. For each trajectory, name the observation that
   would be unlikely if it were true and verify that the source could have
   captured it.
5. Choose the next safe diagnostic by expected information gain:

   ```text
   next_action = argmax_a I(Z; Y_a | Y) / cost(a)
   ```

   Include irreversibility, safety, downtime, and artifact risk in `cost(a)`.
   Prefer a measurement that separates leading trajectories over a stress test
   that merely reproduces a symptom. When likelihoods are qualitative, prefer
   the safe observation that divides the most leading trajectories, exercises
   a known-capable source, and changes the system least.
6. Reconcile the new slice into the same timeline. Revise or split hypotheses;
   never rewrite an inference as an observation.

Do not create a Bayesian service or install a probabilistic library by default.
Markdown, a table, and a compact graph usually satisfy the 64K/Binder rule.
Automate only when repeated observations or quantitative likelihoods make the
extra mechanism earn its keep.

## Agent coordination

After serial discovery, bounded agents may collect independent projections:
logs, physical topology, application state, artifact metadata, or relevant
research. Give each the exact authority and time interval it needs. One root
integrator owns the timeline and hypothesis graph; one QA pass attacks causal
claims and checks whether cited absences were actually observable.

Do not let parallel agents independently declare root cause. Their outputs are
measurements to reconcile.

## Output contract

Report:

1. confirmed observations and their sources;
2. possible state trajectories;
3. evidence supporting and disconfirming each trajectory;
4. unresolved observational equivalence;
5. the next highest-information safe observation;
6. what remains impossible to claim.

Examples include reconstructing a hardware incident from pstore, PCIe snapshots,
and physical interventions; locating a regression across deploy and service
events; or inferring missing facade geometry from camera poses, sparse matches,
and dense coverage. In each case, the visible slices constrain a
higher-dimensional history without becoming the history themselves.
