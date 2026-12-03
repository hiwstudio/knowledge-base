---
title: yt-dlp section downloads that emit tiny 'partial file' stubs need ffmpeg reconnect downloader-args
tags: yt-dlp, ffmpeg, networking, video-pipeline
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-03
updated: 2026-08-03
---

Symptom: `yt-dlp --download-sections` exits 0 but writes a ~262-byte mp4.
yt-dlp's stderr (only visible if you do NOT swallow it) shows the real cause:

    stream 0, offset 0x50bb: partial file
    Output file is empty, nothing was encoded

Deterministic at the same offset, and only reproducible under load / on a slow
or lossy link. ffmpeg is the downloader for section ranges; its HTTP reader
gives up on a dropped stream instead of resuming.

Fix:
    --downloader-args "ffmpeg:-nostdin -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 10"

262 bytes -> 3.0 MB on the same clip.

Companion measures for a slow link (~65 KiB/s measured):
  - cap the format height (480p; 720p simply cannot finish in a sane timeout)
  - --concurrent-fragments 5
  - --no-continue (a truncated .part otherwise resumes into the same stub)
  - retry an empty download ~3x before discarding the candidate; it is transient
  - when ranking candidate windows, demote deep offsets — a shallow window you
    can actually fetch beats a marginally better one 40 minutes into a video

Two related traps found alongside it:
  - subprocess timeouts on yt-dlp DO NOT fire with capture_output/communicate(),
    because the child ffmpeg inherits the pipes and keeps them open. Use Popen
    with stdout/stderr redirected to temp FILES, and kill the whole process tree
    (`taskkill /F /T /PID` on Windows) on timeout.
  - do not classify "timed out" as an offline/network-down signal. A timeout is
    per-candidate; treating it as offline aborts a run that would have succeeded.
