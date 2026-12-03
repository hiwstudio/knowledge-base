---
title: Give each format its own engine folder registering into a shared core, not a fork - MixFix/SPLIT separation cost ~10 touch points
tags: architecture, refactoring, engines, mixfix, split, registry
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-19
updated: 2026-08-19
---

Done 2026-08-19 on user request: "keep MixFix independent, make Split MixFix its
own engine folder inside the MixFix directory".

Two readings, and the choice matters:
  * hard fork  -> two codebases, every core bug fixed twice. Directly against
                  the stated goal (reliability), so rejected.
  * own folder + shared core -> chosen.

`split/` owns pipeline (SplitPipeline + SPLIT_STAGES + the split_plan stage),
render, schema, prompt, defaults (config block + project template), CLI
(`python -m split run|preview|status`) and its own tests/. It imports the core;
the core never imports it.

The mechanism is a tiny registry, `mixfix/modes.py`:
    STAGES / RENDERERS / KNOBS / CLI, keyed by mode name.
`import split` registers everything. MIX and FIX register themselves from
pipeline.py the same way, so nothing is special-cased. `renderer=None` means
"use the core renderer", which is what MIX/FIX pass.

Total footprint was smaller than expected — SPLIT touched ~10 files but almost
all of it was already isolated: one stage method, one renderer, one validator,
one prompt, one template, one config block, plus mode strings in the CLI and a
DB CHECK constraint (kept: existing rows).

Traps hit during the extraction:
  * Extracting a validator by regex also swallowed RELEVANCE_TIERS, a constant
    core doctrine (select_clip) depends on. Grep for the extracted symbols'
    NEIGHBOURS, not just the symbol.
  * `templates.builtins()` returns a literal list, so an outside engine cannot
    append to it — added `EXTRA: list[dict]` that builtins() splices in.
  * The paused-gate message hardcoded `python -m mixfix.cli preview`, which is
    the wrong command for a split run. Registry entry `modes.CLI[mode]` fixed it.
  * A runtime-only `--vertical` flag was invisible to every other consumer: the
    review board built a LANDSCAPE draft for a portrait short. Persist framing
    as a node parameter on `assemble` at run creation instead, so assemble, the
    draft and the node canvas all read one fact.
