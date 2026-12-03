---
title: Do not attribute an intermittent download failure to an engine without an A/B of the identical command under equal load - and delegating to another engine drops the guards your wrapper had
tags: diagnosis, yt-dlp, networking, mixfix, clipinn, timeouts, measurement
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-12
updated: 2026-08-12
---

﻿Two engines on this machine download YouTube sections with near-identical yt-dlp argv:
MixFix Engine and Clipinn. On 2026-08-10 MixFix appeared to stall at 600s on links
Clipinn pulled in ~45s, and I reported that as an engine difference. It was not.

Measured 2026-08-12, same URL, same window (a deep offset, 697s into a long upload):
  - through MixFix''s route          -> FAILED, audio-only after 3 attempts, 3853s
  - Clipinn called directly          -> FAILED, audio-only after 3 attempts, 4027s
  - bare yt-dlp, machine idle        -> OK, 47.9s (ipv6) and 34.3s (forced ipv4)
  - through MixFix''s route again    -> stalled, killed at 600s
What actually differed on the day the engines looked different: an unrelated render
(engine.run) was pinning the machine through every probe.

Rules this earns:
1. Before attributing an intermittent failure to one component, run the IDENTICAL
   command through both paths, back to back, under the same load. Sequential probes on
   different days measure the link, not the code.
2. Check what else is running. `Get-CimInstance Win32_Process` + per-process CPU. A
   concurrent encode changes network AND ffmpeg timing enough to invert the result.
3. An ffmpeg holding a CDN connection with ~1s of CPU over 20 minutes is receiving
   nothing — that is a stalled read, not slow work. CPU time is the tell.

Hypotheses tried and DISPROVED for this failure (do not re-run these):
  - resolution floor / missing yt-dlp retries / AV1 vs H.264 (measured: both succeed)
  - IPv6 path to googlevideo (forced -4 made no difference; both succeeded when idle)
  - missing `--downloader-args "ffmpeg:-nostdin -reconnect 1 -reconnect_streamed 1
    -reconnect_delay_max 10"` on Clipinn''s path. These ARE worth having and Clipinn
    still lacks them, but adding them did not fix this: still timed out at 600s.

Second lesson, independent of the diagnosis: DELEGATING TO ANOTHER CODEBASE INHERITS ITS
MISSING GUARDS. MixFix''s own downloader kills the process tree at download_timeout_s.
Clipinn''s uses subprocess.run with no timeout. Routing sourcing through Clipinn silently
dropped the stall guard, and one 7.5s clip then held a run for 3853s. Fix: run the other
engine''s entry point in a CHILD PROCESS you can kill with its tree (taskkill /F /T on
Windows), never an in-process import, whenever the callee does blocking I/O. When you
adopt someone else''s function, audit what your own wrapper was doing that theirs is not.
