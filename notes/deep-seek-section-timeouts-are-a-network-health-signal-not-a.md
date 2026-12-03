---
title: Deep-seek section timeouts are a network-health signal, not a depth problem - verify with one isolated deep fetch before touching the ranker
tags: yt-dlp, networking, sourcing, mixfix, measurement, debugging
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-21
updated: 2026-08-21
---

Voyager-1 run, 2026-08-20/21. A research_extract pass reported `network call timed
out after 300s` on exactly the candidates whose windows sat deepest in their
uploads (41 min and 57 min in), while shallow windows succeeded. The tempting
conclusion — deep seeks are expensive, so reinstate a depth penalty in
candidate_score — is WRONG, and mixfix/CLAUDE.md explicitly warns against it
(a depth penalty biases every scene toward intros and fights archive-first).

The decisive test is one isolated fetch at the SAME depth, outside the pipeline:

    py -m yt_dlp --cookies-from-browser firefox --download-sections "*3442-3475" \
      -f "bv*[height<=480][vcodec^=avc1]+ba[ext=m4a]/..." <url>

Measured: 57.5 minutes deep, 33.6s window -> 1.18 MB in 39.7s total.
Shallow (2 min deep), 20s window -> 815 KB in 10s.
Depth costs a little latency, nothing like a timeout.

What was actually happening: the connection was degrading ahead of a multi-hour
outage. The proof was in the failure SHAPES in one prefetch log:
  - items 1-4: clean 300s timeouts (transfer stalls, link dying)
  - item 5:    FAILED in 16868s  (~4.7h — sat through the outage)
  - items 6-8: FAILED in 15-24s with
               "Unable to download API page: HTTPSConnection(host='w..."
A fast DNS/connection error is a dead link; a 300s stall is a sick link; neither
is a property of the window being requested. Read the durations, not just the
word "timeout".

Diagnostic ladder that settled it (from lessons/youtube-throttling.md):
  1. isolated fetch succeeds while the batch fails -> throttling or link health
  2. check the streak guard resets on success (mixfix/pipeline.py sets
     consecutive_timeouts = 0 right after a completed extract_section) — a guard
     that never resets latches "link looks down" onto every later scene
  3. only then consider ranking changes

Also built prefetch_clips.py in the engine: walks the same candidates, calls the
engine's own extract_section (identical segment cache + staging key
`<sid>_<video_id>_<clip_start_ms>`), paced with a gap, OUTSIDE the run's
download_timeout_s budget. The pipeline skips any clip whose staging file already
exists, so pre-fetching is a pure accelerator with no engine changes. Useful
whenever throttling makes in-run passes do zero useful work.
