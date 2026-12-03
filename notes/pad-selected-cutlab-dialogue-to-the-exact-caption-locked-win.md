---
title: Pad selected CutLab dialogue to the exact caption-locked window after AAC packet trimming
tags: cutlab, audio, throughcut, ffmpeg, segment-download
project: Throughcut
agent: codex
confidence: high
created: 2026-10-01
updated: 2026-10-01
---

What: A fetched YouTube segment can report the correct AAC stream duration while a direct PCM conversion ends early; a 599.760 s range yielded only 599.609 s when resampled to 48 kHz.
Why: AAC packet timestamps and trailing discard metadata can make the decoded sample count shorter than the MP4 stream duration. Rebasing timestamps helps; a tiny silent pad then aligns the PCM asset to the exact caption-locked CutLab range.
Use when: Importing selected podcast ranges into CutLab and the dialogue WAV is shorter than the EDL clip despite the source container covering the target time.
Evidence: On John Kiriakou #661, 44.1 kHz extraction with aresample=async=1:first_pts=0,apad=pad_dur=0.2,atrim=duration=599.760000 produced a 599.760 s WAV; CutLab preview rendered the source window at the locked duration.
