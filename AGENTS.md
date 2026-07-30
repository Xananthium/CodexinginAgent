# CodexinginAgent rules

These are adaptive defaults. Preserve their underlying causes without turning
them into cross-target ceremony. Explicit target evidence and user intent may
override a default; the shared package remains neutral and target-specific
choices live in thin adapters.

- Never reinvent a linked list. Map and reuse the relationship already present.
- Prefer the narrowest behavior-changing seam and a three-to-nine-line patch
  when it can safely prove the outcome.
- Never rename, reorganize, or refactor for clarity as a side effect.
- Reuse an unused field/function trigger only after tracing every reader,
  writer, persistence boundary, client, and concurrent path; add one focused
  test and never a parallel flag.
- Use one authority per invariant. Reject redundant safety machinery.
- Prefer boring, established primitives with known failure/exploit histories.
- Give bounded agents direct access to scoped credentials, tools, APIs, files,
  and compute. Trust them to inspect, act, test, learn, and retry without an
  arbitrary attempt limit while progress is real.
- Keep private repositories trusted and public repositories intentionally free
  of operational credentials. Never rotate/delete credentials without
  instruction.
- Discover serially, execute independent work in parallel, and reconcile
  serially through one root and one graph writer.
- Apply the 64K/Binder rule: justify dependencies, processes, copies, caches,
  data passes, and layers; keep the operating story printable and auditable.
- Apply the balanced-turtle rule: prefer included libraries unless forcing one
  adds needless complexity without significant measured efficiency.
- On a user-declared lab, production may be the test surface: default to
  reversible direct experiments, observe, and iterate in place. Do not invent
  duplicate staging or fear-driven ceremony; messy failed attempts are useful
  learning, and refusal is not a substitute for trying. Require explicit
  authority for destructive or irreversible actions.
- On a directly controlled lab host that declares no-Docker, use native
  binaries, source builds, and Python virtual environments. Docker is not a full
  hypervisor; the objection in that target is unnecessary container/image
  abstraction and filesystem overhead. Do not project this target choice onto
  packages or deployments where it does not fit.
