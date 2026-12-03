---
title: A throttled YouTube client can still full-download at 850 KiB/s while range-fetching a 13s window stalls forever - cut locally from one archive instead
tags: yt-dlp, ffmpeg, throttling, networking, b-roll, sourcing, mixfix, measurement
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-18
updated: 2026-08-18
---

Measured 2026-08-18 on MixFix SPLIT sourcing, after six wrong diagnoses.

SYMPTOM: `yt-dlp --download-sections` opens the CDN connection and then receives
nothing. ffmpeg sits with ~1s of CPU across 25 minutes, no progress lines, no
error. Killed by the wall clock, it looks exactly like a stall or a dead link.

THE TELL, only visible if you do NOT swallow yt-dlp's output:

    [download] Sleeping 11.00 seconds as required by the site...
    [download] Destination: ...mp4
    (then nothing)

That is throttling, not a stall. With --retries 10 --fragment-retries 10 the
sleeps stack until any wall-clock ceiling fires, so raising the timeout does not
help — 600s and 1500s both died the same way.

THE MEASUREMENT THAT SETTLED IT: the same video, same session, same minute.
  - 13-second window via --download-sections  -> nothing in 1500s, 3 attempts
  - the entire 257 MB file via yt-dlp's own HTTP downloader -> 5m09s @ 850 KiB/s
A second archive: 83 MB in 78s. Then every window cut locally with ffmpeg in
about a second each.

WHY: --download-sections uses ffmpeg as the downloader, issuing range requests.
Those are what get starved. yt-dlp's native downloader on a full file is a
different path (sustained request, resume support) and is not throttled the same
way. Standalone section fetches succeed because they start with a clean rate
budget; inside a run, archive resolution + transcripts + prior downloads have
already spent it.

RULE: when a piece is cut from ONE archive (a fight, a match, a launch), download
the archive ONCE in full and cut every window locally. N section-fetches become
1 request, re-cutting a window costs a second instead of a round trip, and the
throttler stops mattering. Cost is disk and a slower first download.

PROCESS LESSON, which is the expensive part: six hypotheses died on contact with
measurement (deep offsets, itag/480p, missing reconnect flags, lost politeness
spacing, the argv, the wrapper). Every one was reasoning about a failure whose
output was being discarded — clipinn captures yt-dlp with capture_output and only
surfaces it on success, and the caller kept 400 chars of tail that the child's
own traceback filled. Making the failure speak took ten minutes and should have
been step one. Write the full fetch log to a real file next to the artifact and
KEEP IT ON FAILURE; report the ERROR/HTTP/Sleeping lines, never a blind tail.

See also [[do-not-attribute-an-intermittent-download-failure-to-an-engi]] —
same investigation, earlier and wronger conclusion.
