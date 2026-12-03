---
title: Derive built-in pipeline templates from the code's own stage constants, and mark template-built runs so resume never back-fills defaults
tags: architecture, pipelines, templates, node-graph
project: node-production-os
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

Turning a staged pipeline into something you can start FROM a canvas needs a template: a named stage
list plus per-stage parameters plus a declaration of its inputs.

Two things that are easy to get wrong:

1. **Do not ship built-in templates as seed files.** Generate them from the pipeline's own stage
constants (`MIX_STAGES` / `FIX_STAGES`) at read time and merge saved `templates/*.json` over them.
A seeded file drifts the moment someone adds a stage to the constant, and there is no bootstrap
step to forget. A saved template with the same name shadows the built-in.

2. **A run built from a template must record that fact** (`runs.template`). The resume path calls
`ensure_stages(run_id, DEFAULT_STAGES)` to migrate older runs, which ADDS any missing stage — so a
custom template that deliberately omits stages gets them silently reinstated on the first resume.
Skip `ensure_stages` entirely when `runs.template` is set: the template's stage list is the author's
choice, not a stale run to migrate.

Let the template declare its inputs — `{key, label, path, field}` — and generate the creation form
from that. MIX writes `input/topic.json` via `field`, FIX writes raw text to `input/source.txt` with
`field` omitted. One mechanism, no per-mode branching in the UI.

Creation must never execute. Return the exact CLI command instead: an operator-brain pipeline needs
a terminal to raise and consume AI tasks, and a web button can't provide one. Same contract the
review board already uses ("rerun `mixfix run`").

Two safety rules, both of which earned a test: validate the project name against
`[A-Za-z0-9][A-Za-z0-9._-]{0,63}` BEFORE building any path (it becomes a directory name, so a
request must never pick the path), and never overwrite an existing input file — report it as
skipped, because user-dropped input is sacred.
