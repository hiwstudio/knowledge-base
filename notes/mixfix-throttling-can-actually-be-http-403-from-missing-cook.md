---
title: MixFix 'throttling' can actually be HTTP 403 from missing cookies - test a full-file download before concluding throttle, and never diagnose through a buffering pipe
tags: mixfix, yt-dlp, cookies, 403, throttling, debugging, method, throughcut
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-09-09
updated: 2026-09-09
---

Found 2026-09-09 on ThroughCut srs-kegan-gill-326 after a full day was lost to a wrong diagnosis.

SYMPTOM: assembly_extract "network call timed out after 300s" on chunk 1/22. A hand 40s
section fetch also exceeded 300s. Read as the known size-throttle and the documented
"stop 30-60 min of true silence" protocol was applied. WRONG - waiting a full day changed
nothing, because nothing was being throttled.

THE ACTUAL CAUSE: HTTP Error 403: Forbidden on the media URL, because cookies.txt had been
DELETED from the repo root and the fetch was running with no cookies at all. Metadata calls
kept working the whole time (6-13s), which is what made it look like a healthy link with a
throttled transfer.

THE MEASUREMENT THAT SETTLED IT (do this FIRST, it takes 20 seconds):
  yt-dlp -f 394 <url>                          -> ERROR 403 Forbidden, 0 bytes
  yt-dlp --cookies-from-browser firefox -f 394 -> 40.85 MiB in 18s at 2.23 MiB/s
Same video, same minute. A full-file pull of a SMALL format is the cheapest possible probe
and separates auth failure from throttle instantly. A section/range fetch cannot - it stalls
identically under both.

TWO METHOD ERRORS THAT HID IT:
1. `yt-dlp ... 2>&1 | tail -5` and `| grep '[download]'` buffer, so a backgrounded probe wrote
   an EMPTY output file and I "saw" a hang that was really an error message I never read.
   Never diagnose a network hang through a pipe that buffers. Print raw, then read.
2. A bare `ffmpeg` on PATH is ImageMagick's 4.2 and fails section muxing with "exited with
   code 1" in ~17s. That is an ffmpeg error, NOT a fast network. Pin config.yaml's ffmpeg_dir
   before drawing any conclusion from a fast failure.

ENGINE WIRING: research.py picks cookies as `cookies.txt next to config.yaml` FIRST, and only
falls back to research.cookies_from_browser (firefox) if that file is absent. config.yaml
already said firefox, so deleting cookies.txt should have been safe - but the assembly extract
path still 403'd, so verify the fetch actually carries cookie args before trusting config.

STILL TRUE, SEPARATELY: with cookies present, full-file download runs at MiB/s while
range-fetching the same video stalls. That is the pre-existing note
`a-throttled-youtube-client-can-still-full-download-at-850-ki`. Fallback stands: pull the file
once, cut windows locally into archives/ as {id}_{start-8000}-{end+8000}_{max_height}.mp4.
