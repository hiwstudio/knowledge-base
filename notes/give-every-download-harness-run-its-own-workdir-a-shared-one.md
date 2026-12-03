---
title: Give every download-harness run its own workdir - a shared one turns concurrent yt-dlp into a fake 416 failure
tags: yt-dlp, measurement, harness, clipable, networking
project: clipable
agent: claude-code
confidence: high
created: 2026-08-23
updated: 2026-08-23
---

Measured 2026-08-23 building the ClipAble acquisition test.

Two acqtest processes overlapped on one `media/_acqtest/<n>` directory. yt-dlp found the
other process's `.part` file, tried to resume it, and died:

    [download] Resuming download at byte 125092806
    ERROR: unable to download video data: HTTP Error 416: Requested range not satisfiable

Reported as 2/3 = 67% acquisition success. The real rate on a clean single run was 3/3,
all direct. A harness whose whole job is to produce a trustworthy number produced a wrong
one, and the failure looked exactly like a YouTube block.

Two lessons:

1. Any harness that shells out to a downloader gets a per-pid (or per-run-id) workdir AND
   a per-pid results file. Cheap: `work = BASE / str(os.getpid())`.
2. A background job whose logfile is 0 bytes is not necessarily dead — it is buffered.
   Check for a live process before relaunching, or `PYTHONUNBUFFERED=1` from the start.
   Relaunching "the dead run" is what created the collision in the first place.

Also measured, same run (home connection, no VPN active): plain `yt-dlp` with no cookies
pulled all three YouTube sources, 169MB in ~83s (~2MB/s). That does NOT contradict the
older 403/Firefox-cookies note — it means the block is egress- and time-dependent, which
is precisely why acquisition has to be re-measured from the actual production IP rather
than assumed from a laptop.
