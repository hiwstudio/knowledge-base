---
title: MixFix assembly window fetch dies on the stall guard, not the timeout - YouTube forced sleeps on minutes-long range requests look like a stall
tags: mixfix, yt-dlp, throttling, stall, config, bugfix, networking
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-30
updated: 2026-08-30
---

Found 2026-08-30 running MixFix assembly on JRE #2546 over a throttled link.

SYMPTOM: assembly_extract fails "network call timed out after 245s" on every window,
zero bytes cut, while a plain metadata call is healthy (6s).

NOT what it looks like. It is not the download_timeout (that scales:
max(300, window_s * download_timeout_per_s=3.0), ~1160s for an 8-min window), and it is
not the AV1 range-fetch trap (the selector correctly resolved 135+140 avc1). Verified by
hand: a 40s slice of the same video pulled clean in 36s at ~37 KiB/s.

THE ACTUAL CAUSE: the STALL guard (stall_s, default 240). An assembly window is minutes of
video, and on a slow link YouTube answers a large range request with "Sleeping N seconds as
required by the site". During that sleep the .part does not grow, so a 240s stall guard
fires mid-download even though the fetch is fine — a forced sleep is indistinguishable from
a stall to a guard that only watches file growth. Seconds-long b-roll never triggers the
sleep, which is why this only shows up in assembly/FIX with long windows.

FIX: stall_s and first_byte_grace_s are read from config.yaml research: (they default to
240 and were unset). Raised to 480, then 900, so a rate-limit sleep is tolerated; the
per-second download budget still bounds a genuinely stuck fetch, so it dies eventually, just
later. This is the right lever — NOT lowering max_height, which would degrade the podcast's
own picture (in assembly the fetched window IS the main video, not scaled-down b-roll).

SEPARATE, COMPOUNDING: the link itself degrades under sustained fetching. Measured the same
session drop from 37 KiB/s to 3.6 KiB/s after repeated pulls. At 3.6 KiB/s a multi-minute
window is tens of minutes and no stall_s saves it — the bytes are not flowing. When a fetch
stalls, FIRST time a bare slice to separate "guard too tight" (raise stall_s) from "link is
throttled to a crawl" (back off, wait, do not hammer — hammering deepens it). Both were true
here, in that order.
