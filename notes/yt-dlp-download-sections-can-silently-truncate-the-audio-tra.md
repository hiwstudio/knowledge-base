---
title: yt-dlp --download-sections can silently truncate the AUDIO track and exit 0 - verify audio duration matches video, retry the section
tags: yt-dlp, audio, clipinn, clipable, download, bugfix
project: clipable
agent: claude-code
confidence: high
created: 2026-09-10
updated: 2026-09-10
---

Measured 2026-09-10 on ClipAble job 74 (may, raw engine, 5 ranges): 4 of 5 clips went
silent mid-video. Not the render - the downloaded section.mp4 already had it:
range_1 video 253s / audio 75.7s, range_3 333s / 105s. The render copies it faithfully.

Intermittent: re-downloading range_1 with the identical call gave 253s/253s.
Scan of every clipinn project found ~25 more segments with the same defect going back
weeks (clipable-4, 25, 30, 43, 58, 61, 62, 67, 68, 69, 72, 75, ...), so it is a
standing CDN fragment drop, not one bad day.

clipinn already guarded the mirror case (has_video: section came back audio-only) but
nothing compared stream durations. Fix in clipinn:
- utils.audio_gap_s(path): ffprobe stream durations, video - audio; MAX_AUDIO_GAP_S = 1.0
- youtube.download_section: delete + retry (3 attempts) when gap > 1s, same as audio-only
- pipeline.stage_download: a cached segment with a gap is re-downloaded, not reused
- tests/test_smoke.py::test_audio_gap_detected (lavfi 5s video + 2s sine)

Check for it: ffprobe -show_entries stream=codec_type,duration - format duration alone
hides it (it reports the longer stream).
