---
title: Reference sourcing: gate candidates on YouTube storyboard tiles (no window download), deep-link the human, download only the winner
tags: sourcing, mixfix, storyboard, yt-dlp, workflow, b-roll, youtube
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-30
updated: 2026-08-30
---

New reference-sourcing workflow for MixFix assembly/FIX, built 2026-08-30, replacing
"download every shortlist candidate's window, then judge frames".

STAGES
  1. title       rank by title (illustrative scenes)
  2. transcript  rank by transcript (exact scenes only — most b-roll has no captions,
                 so requiring one here throws away good footage; see the b-roll note)
  3. storyboard  crop YouTube's scrubber-preview tiles spanning each candidate's window
                 and judge on THOSE. No window is downloaded. One board (whole video,
                 ~200KB, ~3s via `yt-dlp -f sb0`) replaces N range-fetches.
  4. human       every shortlist item carries a deep-link (`url&t=<start_s>`); the human
                 opens the exact moment and makes the final visual call.
  5. winner only download the ONE chosen window, run the download-time quality gates
                 (truncated file, too-low-res), ingest. A winner that fails advances to
                 the next candidate instead of failing the scene.

WHY: the old flow downloaded a window per candidate just to frame it, and those 245s
throttle-timeouts killed whole scenes (7 of 17 on the first JRE run). Moving the download
out of the sourcing loop means sourcing never touches the throttle; only the winner does,
and a winner failure degrades gracefully.

WHAT THE STORYBOARD GATE CATCHES that title+transcript cannot: right topic / wrong picture.
Measured on JRE: rejected a full-width CBS "KILLER WHALE LEARNS TO TALK" lower third, a
talking-head-in-a-room under a Tower-of-London title, and watermark/text-card belugas —
all of which had perfect titles and transcripts.

THE REAL LIMIT (verify by frame, do not trust the tile as final): tiles are 160x90 and
sampled at a few points across the window, so a THIN lower-third or a CORNER watermark
present in the actual footage can be invisible in the tile. On the same run a Tower-of-
London pick looked clean in the tile but the rendered second carried a curator name-banner
and a channel watermark. So the gate is a SUBJECT + gross-composition filter; fine detail
(sharpness, thin banners, small logos) is the human's job at stage 4. Do NOT run it fully
autonomous and treat model-on-tiles as the final cut — that is what let the banner through.

IMPLEMENTATION
  research.py: `storyboard_tiles(url, vid, start_ms, end_ms, duration_s, out_dir, n=3)`
    downloads sb0 mhtml once (cached under archives/storyboards/<vid>.mhtml), `_storyboard_sheets`
    parses the sprite sheets, `_tile_at(t_s, dur_s, counts)` maps a timestamp to (sheet, cell)
    handling the partial last sheet, PIL crops 160x90 tiles. Returns [] with no storyboard
    or no duration -> caller falls back to the old download-and-frame path (offline fixtures
    return [] so existing sourcing tests still cover that path).
  pipeline.py stage_research_extract: storyboard-first per candidate; `_deep_link(url, ms)`
    for the payload's `watch_at`; the winner's real window is fetched AFTER the verdict.
  ai/tasks.py select_clip: told the images are low-res storyboard previews, judge subject +
    gross composition, don't reject for mere softness, human confirms on the deep-link.
  Tests: tests/test_storyboard.py (tile mapping + mhtml parse). Full suite 215 green.
