---
title: Keep archival repair masters separate from verified efficient upload encodes
tags: ffmpeg, youtube, upload, qc, all-tron
project: all-tron
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

What: Preserve an approved high-bitrate repair master, but make a distinct efficient upload derivative when upstream transfer is slow; do not overwrite or silently substitute the archival master.
Why: Ultrafast CRF15 join repair prioritized fast low-memory correction and yielded a 1.061 GB 7:44 1080p30 file. A fast CRF19 delivery encode reduced it to 302.9 MB without editorial changes.
Use when: FFmpeg copy the exact narration AAC, preserve dimensions/frame clock and avoid frame caps. Verify full decode/frame count, zero black intervals, full-frame SSIM against the approved master, and compressed audio packet hashes. Keep separate SHA-256 values for approved source and uploaded derivative.
Evidence: All Tron AL-0005 upload-copy-manifest.json: 13,921 frames, 1920x1080/30fps, full-frame SSIM 0.99444, bit-identical AAC packet hash, zero pure-black intervals; master c348d6d9..., delivery 684a6516.... No regeneration or edit changes.
Recovery: Save the YouTube insertion receipt immediately before thumbnail or readback calls; checkpoint confirmed byte offsets and a gitignored private resumable URI, never print/share the URI. Resume by querying server status, not blindly restarting an insert.
