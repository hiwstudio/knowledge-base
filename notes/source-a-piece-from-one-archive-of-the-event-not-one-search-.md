---
title: Source a piece from one archive of the event, not one search per scene — per-scene search rediscovers the derivative layer and drifts off the event entirely
tags: b-roll, sourcing, search, video-pipeline, mixfix, archive
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-09
updated: 2026-08-09
---

What: Added archive-first sourcing to MixFix SPLIT. `split_plan` now returns `archive_queries`
(2-3 searches for ONE clean full-length upload of the event); `Pipeline.archive_candidates()`
resolves them ONCE per run, caches under progress['_archive'], and injects that upload into every
scene's candidate pool before per-scene search. The ranker then picks each scene's window inside a
source already known to be clean.

Why, measured on the split-podcast pilot:
  - Two scenes were served by ONE upload at 160s and 457s. One search, two scenes.
  - Every scene that searched independently landed in the derivative layer instead: reaction
    videos with picture-in-picture hosts, phone recordings of a television (TV bezel in frame),
    re-uploads, talk-show segments with news lower thirds.
  - Worse than junk — independent per-scene search DRIFTS OFF THE EVENT. Searching per scene for
    Mayweather-Ortiz beats returned "Mayweather vs Mosley", "Mayweather vs McGregor" and a Boxing
    Hall of Fame DVD filmed at Purdue. A full fight's commentary contains "round", "referee" and
    the fighter's name regardless of WHICH fight it is, so lexical transcript ranking cannot tell
    two bouts apart. That is a distinct failure from wrong-moment or wrong-presentation: it is the
    wrong EVENT arriving with a plausible title and a high score.

The mechanism: a popular event has a deep derivative ecosystem sitting on top of very few clean
archives. Per-scene search re-enters that ecosystem every time; one archive lookup escapes it once
for the whole piece. Matches how editors actually work — gather the archive, let it dictate the
shots (Ken Burns / IDA archival practice, already cited in SOURCING.md).

Implementation notes worth keeping:
  - Cache the resolved archive in the progress file, not memory — a resume must not re-search.
  - The run's own source-video guard must cover the archive path too, or a re-upload of the
    source becomes the archive and both panes show the same footage.
  - Anything that iterates progress.values() now needs .get('status'): the '_archive' entry is a
    run-level record with no status field. This broke the accepted-count on first write.
  - archive_queries is OPTIONAL — some pieces have no single event behind them.

Use when: any pipeline auto-sourcing B-roll for a piece about one event (MixFix MIX/FIX/SPLIT,
CutLab, Viral Clip Engine, recaps). Generalises: resolve the shared source once, then take windows.

Evidence: mixfix-engine SOURCING.md "Archive first", tests/test_sourcing.py (20 tests, 112 total).
