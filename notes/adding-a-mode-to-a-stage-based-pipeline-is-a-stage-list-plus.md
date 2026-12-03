---
title: Adding a mode to a stage-based pipeline is a stage list plus one plan stage, but a CHECK constraint on the mode column blocks it until the table is rebuilt
tags: architecture, pipelines, sqlite, migrations, ffmpeg, mixfix
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

What: Added SPLIT (split-screen: speaker top pane, sourced reference footage bottom pane, one-word
captions on the seam) as a third MixFix mode beside MIX and FIX, without altering either.

The cheap part — reuse by contract:
  - SPLIT_STAGES reuses fix_intake, timing_map, research_extract, timeline, render_qa, export
    verbatim. Only the plan stage and the render are new.
  - stage_split_plan returns the SAME SHAPE as replace_plan
    (scenes[] {id, segment_ids, visual_intent, queries}). Because the shape matched,
    research_extract, the timeline builder and the review UI needed zero changes.
    Matching an existing contract is what makes downstream free.
  - Dropped fix_shots from the stage list: shot boundaries + face presence exist to decide when
    covering the speaker is safe, and SPLIT never covers them. A reused stage list is not a
    reason to keep a stage that has nothing to decide.
  - The two-way `"fix" if mode == "fix" else mix` switch in the CLI became a STAGES_FOR dict.
    A third value is the moment a boolean should have been a mapping.

The trap that cost the most: **`runs.mode TEXT CHECK (mode IN ('mix','fix'))`**. SQLite cannot
ALTER a CHECK constraint, and `CREATE TABLE IF NOT EXISTS` silently does nothing to an existing
database — so everything (imports, tests against fresh temp DBs, template creation) passed and
the first real `run --mode split` died on `sqlite3.IntegrityError: CHECK constraint failed`.
Fix = rebuild the table: detect by looking for the new value in `sqlite_master.sql`, then
CREATE/INSERT-by-name/DROP/RENAME in one transaction. Keep the table DDL in a single constant
shared by the schema and the migration so they cannot drift. Safe with child tables present
because python's sqlite3 leaves foreign_keys OFF by default. Back the DB up first and verify
row counts + `pragma integrity_check` after.

ffmpeg specifics for stacked panes:
  - `scale=...:force_original_aspect_ratio=decrease,pad=...` (fit/letterbox) is WRONG for a
    half-height pane fed by 16:9 — the stacked frame is mostly black bars. Use
    `force_original_aspect_ratio=increase,crop=w:h` (fill/centre-crop).
  - Both panes need EVEN dimensions or libx264 rejects the frame; top_fraction 0.61 of an odd
    height produces an odd pane. Round both down to even.
  - One-word karaoke captions: generate an .ass file and use one `ass=` filter, not N drawtext
    filters. Hold each word until the NEXT word starts, or the seam blinks empty between words.
    Font size as a % of frame height (5%) survives 360p and 1920p; a fixed px size does not.
  - Escaping a Windows path inside a filter arg: backslashes to forward slashes, then escape ':'.

Use when: adding a mode/variant to any stage-based pipeline, or building split-screen /
picture-in-picture renders with ffmpeg.

Evidence: mixfix-engine tests/test_split.py (10 tests incl. the migration), lessons/adding-a-mode.md
