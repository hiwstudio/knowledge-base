---
title: When converting 60fps source video to 30fps with setpts=N/(30*TB), place fps=30 before setpts to prevent slow motion
tags: ffmpeg, video, throughcut, framerate, qa
project: throughcut
agent: gemini
confidence: high
created: 2026-10-18
updated: 2026-10-18
---

# When converting 60fps source video to 30fps with setpts=N/(30*TB), place fps=30 before setpts to prevent slow motion

When cutting camera segments from a 59.94/60fps source video (such as JRE #1368) down to a 30fps CFR timeline, using setpts=N/(30*TB) without decimating first maps every source frame N to 1/30s. This doubles the video duration and halves the playback speed to 0.5x slow motion, causing total vocal desync with 48kHz audio.

Always place fps=30 before setpts=N/(30*TB) in the video filter chain (-vf "crop=...,fps=30,scale=1080:1920:flags=lanczos,setsar=1,setpts=N/(30*TB)") to ensure proper frame decimation to 30fps before PTS re-indexing.
