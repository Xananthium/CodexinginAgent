# CodexinginAgent

Codex-native adaptation of
[Xananthium/Graph-Relational-Coding-Agents](https://github.com/Xananthium/Graph-Relational-Coding-Agents).

The original role documents are preserved verbatim as source references. The
adapter changes the execution seam, not the method:

- map symbols and relationships before changing behavior;
- reuse existing fields, functions, routes, lifecycle hooks, and task systems;
- prefer a surgical verified patch over a replacement subsystem;
- trust bounded agents with direct access and iterative ownership;
- parallelize only independent work;
- reconcile through one accountable integrator and graph writer;
- treat observable acceptance evidence as completion.

The plugin carries Xananthium's Hacker's Path, 64K/Binder, direct-trust, and
no-Docker lab rules.

## Layout

```text
.agents/plugins/marketplace.json
plugins/codexingin-agent/
  .codex-plugin/plugin.json
  skills/graph-relational-coding/
    SKILL.md
    agents/openai.yaml
    references/
      codex-adapter.md
      minimal-intervention.md
      upstream/
```

## Install

From a checkout:

```text
codex plugin marketplace add <absolute-path-to-this-repository>
codex plugin add codexingin-agent@xananthium
```

Start a new Codex thread after installation.

## Lineage

The upstream snapshot comes from commit
`604c7010e5957045269977e2f12629f3ab7b9020` of
`Xananthium/Graph-Relational-Coding-Agents`.

MIT licensed. See [LICENSE](LICENSE).
