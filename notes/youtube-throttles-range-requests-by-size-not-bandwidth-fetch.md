---
title: YouTube throttles range requests by SIZE not bandwidth - fetch long MixFix windows in short chunks, and stop hammering a throttled link
tags: mixfix, yt-dlp, throttling, chunking, networking, bugfix, discipline
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-30
updated: 2026-08-30
---

Extends the stall-guard note. Diagnosed 2026-08-30 on JRE #2546 assembly.

THE FINDING: YouTube throttles a googlevideo range request by its SIZE, not just by
link bandwidth. Measured on one video, same session:
  40s slice   -> clean, ~30 KiB/s
  90s slice   -> clean, 2.6 MB / 61s
  180s slice  -> clean once (112s), then began stalling as the link degraded
  8-min window-> stalls to ZERO bytes for 20-30 min, every time
So a long window does not "download slowly", it triggers a hard throttle/sleep and gets
~nothing. No stall_s or timeout raise fixes that — the bytes are not flowing.

THE FIX (implemented): fetch any window longer than `chunk_s` in <=chunk_s pieces and
stitch them. mixfix/research.py YtDlpSource._fetch_chunked: each chunk goes through the
ordinary single-fetch path (recursion, so all its tested retry/health/stall logic applies
per chunk), is cut frame-exact with cut_section (re-encode kills keyframe overlap), and the
pieces are concatenated (-c copy) into the archive segment. b-roll (seconds) never chunks;
only assembly/FIX windows (minutes) do. config.yaml research.chunk_s. Unit-tested:
test_a_long_window_is_fetched_in_chunks_not_one_giant_request.
Chunk size matters and is throttle-dependent: 200s was still too big here (a 160s chunk
stalled), 90s is the working default on this link. Smaller = more requests but each slips
under the throttle.

THE DISCIPLINE LESSON (the expensive part): a throttled link is made WORSE by continued
fetching, and over a long session of probing + retries I drove this link from 37 KiB/s to
near-zero — then could not validate the chunking fix because MY OWN testing had buried the
link. The KB already says "back off when throttled"; I violated it by probing every few
minutes. Correct pattern once throttle is confirmed: STOP all traffic, wait 30-60 min of
true silence, THEN one light probe. An auto-resume watcher must have a long initial cooldown
and a long interval (45 min), not a tight poll — a tight poll is just more hammering wearing
a helpful hat.

STATUS: chunking implemented + tested (218 tests green); the Button run is fetch-blocked
only by the self-inflicted throttle, waiting on a patient cooldown watcher to complete it.
