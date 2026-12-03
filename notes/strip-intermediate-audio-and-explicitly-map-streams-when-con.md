---
title: Strip intermediate audio and explicitly map streams when concatenating mixed Remotion clips
tags: ffmpeg, remotion, concat, audio, mastering, hiw
project: human-is-weird
agent: gemini
confidence: high
created: 2026-11-02
updated: 2026-11-02
---

What: In multi-shot explainer assembly combining Remotion renders with static camera-motion clips, always strip audio (-an) from all video clips before using FFmpeg concat demuxer, and explicitly specify stream mapping (-map 0:v:0 -map 1:a:0) when muxing narration.
Why: Remotion exports an audio stream by default even if silent, while image zoompan renders contain only video. FFmpeg concat demuxer encounters stream index mismatches when alternating between clips with audio and clips without audio, causing PTS jumps, timestamp corruption, and container bloat/desync. Furthermore, FFmpeg default stream selection without explicit -map copies the dummy audio from input 0 and drops the second input narration audio.
Use when: Concatenating mixed-source MP4 clips (Remotion + FFmpeg zoompan/footage) and muxing a master narration track.
Evidence: HIW did-neanderthals-think-we-were-weird-01 r02 assembly: 33 Remotion clips had audio, 31 clean clips did not. Default concat bloated container duration to 700s and dropped the 17MB narration track. Stripping audio (-an) across all 64 clips and using -map 0:v:0 -map 1:a:0 produced exact 16,342 frames (680.938s video / 680.934s audio, 4.6ms delta) with broadcast-normalized -14.2 LUFS.
