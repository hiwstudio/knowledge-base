---
title: HLS concat remux plus separate proxy audio can desync a Throughcut cut; lip-sync QA is required
tags: throughcut, audio-sync, hls, ffmpeg, qa, lip-sync, jensen
project: Throughcut
agent: unknown
confidence: high
created: 2026-11-18
updated: 2026-11-18
---

What: Throughcut long-form QA must include multi-point lip-sync (words vs mouth and speaker/shot changes). Picture-to-picture correlation is not enough. Selected YouTube HLS fragments must be physically joined so the original TS packet clock is kept; the ffmpeg concat demuxer can drop tens of seconds of frames and leave a bogus start_time, so pairing that picture with separately trimmed proxy dialogue puts the cut out of sync by a few seconds that can jump rather than stay constant.

Why: Jensen Huang JRE #2422 review v5 (3hptKYix4X8, intended 45:25-56:00.72) had the right official dialogue (proxy-local 325s = "Anyways, that big invention is deep learning") against a shortened HLS remux (source-video-1080.mp4: start_time 5.427, 20069 frames / 669.64s). A physical join of the same 129 fragments produced 21404 frames / 714.18s starting at official 2699.43. The old remux was missing 1335 frames (~44.5s). Offset vs official was not a clean constant (opening ~5-7s picture-ahead; at cut t=400 the user heard Joe's "How could everybody be wealthy though?" over Jensen's face). A fresh 90s muxed format-18 sample from official 45:25-46:55 was internally in sync and matched the proxy audio (xcorr 0.9998) and the physically joined picture. The official upload was not the problem. render_v4_base.py on disk said atrim=330, but delivered v4-base/v5 audio was still proxy 325. Prior QA never compared lips to words.

Use when: Acquiring Throughcut picture and dialogue from separate HLS and section-download proxies; remuxing selected YouTube HLS fragments; QA of any long-form review or master; diagnosing an A/V sync complaint.

Do: Physically join TS bytes, record official-time origin of t=0, align audio to that clock, then after the final composite extract at least six short clips spread across the video, transcribe the words, and visually confirm mouth and speaker match. Prove a constant offset at all six points before applying one. Confirm official sync with a short muxed combined A/V sample before blaming the source.

Don't: Treat picture correlation, loudness, or decode-only checks as a sync pass. Don't use ffmpeg concat demuxer for selected HLS fragments. Don't force -r 30 on 29.97 sources without stretching audio the same amount. Don't claim a render was watched in sync if lip-vs-word checks were not done.
