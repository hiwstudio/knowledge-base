---
title: clipinn caption fetch fell back to whisper because en.* requests every auto-translated track and earns a 429
tags: clipinn, yt-dlp, youtube, captions, clipable, bugfix, throughput
project: clipinn
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-08-25
---

Measured 2026-08-25 wiring clipinn into ClipAble.

SYMPTOM: "No captions available - downloading audio only for whisper..." on a video that
has perfectly good English captions. Cost: a full audio download plus 237s of CPU
transcription, on every run, for a source whose captions fetch in 17s.

CAUSE, two independent bugs stacked:

1. `--sub-langs "en.*,en"` matches the auto-TRANSLATED tracks too - en-de-DE, en-fr-FR,
   and dozens more. yt-dlp walks them one by one and YouTube answers:

       ERROR: Unable to download video subtitles for 'en-de-DE': HTTP Error 429

2. yt-dlp exits non-zero on that, so `except YouTubeError: return []` threw away THREE
   complete caption files (sub.en.json3, sub.en-en.json3, sub.en-orig.json3) that were
   already written to the temp dir before the 429.

FIX in `clipinn/youtube.py::fetch_auto_subs`:
- ask only for `en,en-orig,en-US,en-GB`
- on YouTubeError, `pass` instead of `return []`, then parse whatever landed, in an
  explicit preference order, returning the first track that yields events

RESULT: 61 caption events in 17s instead of a 237s whisper fallback. ~14x on the probe
stage, and no audio download at all.

GENERAL RULE, the expensive half of this lesson: never let a partial failure discard
artifacts already on disk. The cost of the discard was not an error message - it was
silently taking the 200x-more-expensive path and still producing a correct-looking run.
A fallback that works is the hardest kind of bug to notice.

Throughput note for ClipAble: acquisition runs on ONE home machine, so probe cost is the
scaling ceiling. 17s vs 237s per job is the difference between ~200 and ~15 jobs/hour.
