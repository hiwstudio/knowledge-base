---
title: Stop the screen recorder before any pause, because an unfinished CaptureEngine MP4 has no moov atom and will not play
tags: capture, screen-recording, ffmpeg, mp4, gotcha
project: systemlab-web-design-course
agent: claude-code
confidence: high
created: 2026-12-02
updated: 2026-12-02
---

What: a CaptureEngine recording started at 07:20 was left running when the Claude session hit its usage limit; the machine slept/restarted around 07:42 and FFmpeg never wrote the MP4 index, so rec_*.seg000.mp4 is unplayable (moov atom not found).
Fix going forward: never leave a recording running across a likely pause (usage limits, long background jobs, end of turn waiting on the owner). Stop the segment, then start a new one when work resumes.
Recovery: untrunc with a good reference file from the same recorder, which needs a download and the owner's OK.
