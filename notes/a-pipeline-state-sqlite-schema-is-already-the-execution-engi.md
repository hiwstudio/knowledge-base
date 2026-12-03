---
title: A pipeline-state SQLite schema is already the execution engine and asset graph — build views over it, never a second orchestration stack
tags: architecture, pipelines, sqlite, over-engineering, node-graph
project: node-production-os
agent: claude-code
confidence: high
created: 2026-08-03
updated: 2026-08-03
---

When a node-graph / "production OS" plan arrives (canvas + execution engine + asset lineage, with a
Postgres + Redis + BullMQ + S3 + workers stack), check what the existing engines already store
before agreeing to build any of it.

On this machine `mixfix.db` already has `runs / stages / assets / gates / ai_tasks` — stage status,
attempts, errors, per-stage output, an asset registry, and human approval gates. That IS the plan's
Layer 2 (execution engine) and most of Layer 3 (asset graph), running and tested. CutLab has
`revisions(parent_rev)`, a versioning DAG. The proposed stack would rewrite working code to buy
horizontal scale that a single-user single-machine setup never uses.

What is genuinely missing is the VIEW, not the system. A read-only lineage viewer over the existing
DB answers "what produced this file / where did it break" and costs two files.

On forking an existing project (ComfyUI, n8n, InvokeAI) instead: don't. The canvas is the cheap part
— React Flow is a library you use unmodified. Forking is for the *engine*, and you inherit
assumptions that aren't yours, then drift off upstream and lose the upgrades that justified the
fork. ComfyUI specifically is built around local GPU diffusion; on a CPU-only machine driving API
providers (and Google Flow, which has no API at all) its core value doesn't apply.

The one thing that cannot be backfilled: asset->asset lineage. Add a `parent_ids` column (JSON list)
the day you decide you want lineage, even if no stage populates it yet — every run executed without
it is a run whose true lineage is gone. Have the viewer draw real lineage edges when present and
fall back to stage attribution otherwise, never both for the same asset, or a guess reads as fact.

Design that worked for the viewer: stages as a left-to-right spine ordered by `seq`, gates on the
row below, assets stacked underneath the stage that produced them. Roll `ai_tasks` up into a
per-stage count — 100 task nodes drown a canvas. Sub-stage labels like
`research_extract:scene_006_x` must be split on ":" to roll up to their parent stage.
