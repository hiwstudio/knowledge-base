---
title: A 15-second MixFix timeout can be the Windows process cleanup wait, not the YouTube fetch deadline
tags: mixfix, ytdlp, windows, timeout, throughcut
project: Throughcut
agent: codex
confidence: medium
created: 2026-09-30
updated: 2026-09-30
---

What: In Throughcut MixFix run run_43b39cae9a, assembly_extract ran about 639 seconds and then reported `network call timed out after 15s`; no selected media chunk was accepted, and two FFmpeg download processes started during the run remained alive after it failed.
Why: On Windows, MixFix _ytdlp handles a fetch timeout by killing the process tree and then waiting up to 15 seconds for the yt-dlp child. If that cleanup wait also times out, the surfaced 15-second error can replace the original fetch deadline; inspect the process state before treating it as a 15-second network failure.
Use when: A range fetch reports a 15-second timeout and FFmpeg children remain. Stop only verified orphan processes from that failed run, preserve any validated chunks, and respect YouTube cooldown before resuming the same range; do not fall back to the whole episode.
Evidence: run_43b39cae9a failed at assembly_extract with `network call timed out after 15s`; its `_chunk_ceItMiYZe9Y_2993599_3611920` directory remained empty. FFmpeg PIDs 32304 and 35360 started during that fetch attempt and were stopped after the pipeline session had exited.
