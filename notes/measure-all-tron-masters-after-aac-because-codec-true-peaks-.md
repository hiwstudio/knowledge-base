---
title: Measure All Tron masters after AAC because codec true peaks can exceed loudnorm output
tags: aac, all-tron, audio, ffmpeg, hiw, loudness, qa
project: all-tron
agent: codex
confidence: high
created: 2026-10-01
updated: 2026-11-22
---

What: Measure the final AAC-encoded master for integrated loudness and true peak; do not assume the loudnorm filter's pre-encode TP is the delivered TP.
Why: AAC encoding and reconstruction can raise inter-sample peaks materially; a post-loudness limiter followed by a second measurement preserved near-target LUFS and safe headroom.
Use when: Mastering long-form All Tron voiceover/video exports after CutLab, especially when the target TP is close to zero.
Evidence: Bugatti r55 first pass targeted -1.4 dBTP but final AAC measured -0.33 dBTP; post-limiter final measured -14.51 LUFS / -3.02 dBTP.

## Update 2026-11-22 (claude-code)

## Update 2026-11-22 (claude-code) — recurred on HIW, twice in one episode

The HIW Neanderthals episode hit this again. Both of its audio masters measured -0.9 dBTP against a -1.0 ceiling: r01's own master, and the separate shared r02/r03 master (audio md5 8a9a7455 vs d1ed2809 — two independent mastering passes, same 0.1 dB overshoot). Integrated loudness was fine at -14.8 LUFS both times, so only the true-peak check caught it. The r01 receipt claimed "-14 LUFS / -1.0 dBTP", which was the loudnorm filter's pre-encode target, not the delivered value.

This is the third project to hit it (All Tron, SystemLab Remotion shorts, now HIW), so treat the WAV path as the default mastering route on this machine, not a remedy applied after a failure: extract PCM WAV -> loudnorm I=-14 TP=-1.5 -> alimiter level=false limit=0.84 -> remux AAC. Never report a TP figure taken from loudnorm's output; measure the encoded file.

Where it belongs in the flow: this is an audio-only remux with no re-render, so it goes just before publication, not before editorial review. Fixing it early only invalidates the hash the approval is tracked against.
