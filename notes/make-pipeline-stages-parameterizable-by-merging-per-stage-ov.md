---
title: Make pipeline stages parameterizable by merging per-stage overrides into config in the orchestrator, not in each stage
tags: architecture, pipelines, config, node-graph, sqlite
project: node-production-os
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

To turn a staged pipeline into an editable node graph, the blocker is that stages read config and
project files directly, so a "node" has no editable surface. The cheap fix is NOT to retrofit each
stage with a params argument.

Store a partial config per stage (`stages.params_json`) and deep-merge it into `self.cfg` once, in
the orchestrator loop, just before dispatching that stage:

    base_cfg = self.cfg
    for row in self.state.stages(run_id):
        self.cfg = merge_params(base_cfg, self.state.get_params(run_id, row["stage_name"]))

Every existing `self.cfg[...]` read inside all 15 stages became overridable with zero edits to any
stage. The merge must be recursive and non-mutating — a shallow `update` on `render` would drop
width/height/fps when overriding `transition_s`, and mutating the caller's config leaks one stage's
override into the next.

Persist ONLY values that differ from the default. Storing the whole resolved config freezes that
node against future config.yaml edits — the point is that untouched nodes keep tracking the file.

Drive the editor UI from a `STAGE_KNOBS = {stage: [config sections it reads]}` map plus the config
itself: flatten the relevant slice to dot-paths and render typed inputs. No separate JSON schema to
drift out of sync, and nodes only offer knobs they actually use.

Invalidation is the other half — params are useless if the stage is already `done` and never
reruns. `invalidate_from(run_id, stage)` sets that stage and all with `seq >= it` to pending,
clearing started/finished/error/output. Three non-obvious rules:
- KEEP `attempt` — it is the stage's history, not its state.
- REOPEN any `<stage>_approval` gate in the affected range. An approval was granted for specific
  content; leaving it approved lets regenerated, unreviewed output walk through a human checkpoint.
- REOPEN a `done` run to `paused`, or the CLI's resume check starts a fresh run instead.

Assets are never deleted on invalidation — they stay in the append-only library and the lineage
graph keeps showing what the previous attempt produced.
