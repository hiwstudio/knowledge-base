---
title: Selected YouTube HLS fragments need a continuous TS packet clock to avoid accumulated edit drift
tags: audio-sync, ffmpeg, hls, segment-download, throughcut, timing
project: Throughcut
agent: codex
confidence: high
created: 2026-10-03
updated: 2026-11-15
---

What: If direct YouTube range input stalls, web_safari HLS metadata plus bounded urllib fragment downloads can retrieve only the selected source window.
Why: FFmpeg concat-demuxer duration guesses for separate TS files accumulate timeline drift; physically join TS bytes and remux the continuous original packet clock instead.
Use when: A long podcast segment must be downloaded without fetching the whole episode, or caption offsets drift across separately remuxed fragments.
Evidence: Throughcut JRE 2525 selected 163 HLS fragments covering about 159–1042s, not the full episode. Per-fragment concat accumulated about 4s drift. Physical TS join/remux preserved source clock; source duration 883.202307s, original first packet 159.172789, remux first packet 0.012993.
Timing: Exact source origin is original packet PTS minus remux packet PTS. Preserve identical picture and dialogue offsets; document any sub-frame quantisation.
FFmpeg downloader options: use ffmpeg_i for input flags such as rw_timeout; plain ffmpeg arguments are inserted after inputs and cannot bound a stalled input open.
Privacy: Do not store signed media URLs or browser cookies in shared knowledge.

## Update 2026-11-13 (codex)

What: For a bounded YouTube HLS source window, fetch only playlist segments overlapping the selected source timestamps, then join/remux while preserving the packet clock; yt-dlp section seeking may stall on HLS and produce no finalized file.
Why: HLS seeks can walk large portions of the source before reaching the target, whereas the VOD playlist exposes segment durations and URLs that allow a precise time-window filter. Keep a small audition proxy for dialogue review, but use selected native-resolution fragments for the final picture.
Use when: A long podcast source must be clipped without downloading the full episode, especially when yt-dlp/FFmpeg `--download-sections` remains in HLS setup or produces an empty `.part` file.
Evidence: JRE #2422 (`3hptKYix4X8`): metadata format 270 yielded a 1080p AVC VOD playlist; selecting only 129 fragments spanning 2699.40–3413.58s fetched 88,928,888 bytes for a 2700–3410s window. Remuxed picture plus bounded 40:00–57:00 proxy audio gave a verified 1080p/48kHz excerpt. No full episode video was downloaded.
Timing: Measure playlist `#EXTINF` cumulative times, include segments covering both boundaries, trim by `requested_start - first_segment_start`, and preserve the resulting source zero in the project provenance.

## Update 2026-11-15 (codex)

What: Keep selected HLS picture fragments on a continuous TS packet clock, and separately measure the local offset when dialogue comes from a bounded section-download proxy. In Jensen Huang JRE #2422, matching the proxy’s own video to the selected HLS window showed that proxy-local 330s corresponds to HLS-window 0s; proxy trim 325s made dialogue five seconds early.
Why: Requested section boundaries and fragment timestamps do not guarantee the active media begins at that exact local playback time. A proxy can carry an earlier keyframe lead-in, so duration math alone misses the offset.
Use when: Picture and dialogue are acquired from separate HLS and yt-dlp section downloads. Estimate the offset by matching speaker-region frames over early, middle, and late parts of the chosen window; trim the audio to that measured value and repeat the check after compositing overlays.
Evidence: 64 samples at 10-second intervals over 635.7s gave HLS/proxy picture mean correlation 0.9444 (median 0.9727) at offset 330s; final picture/HLS mean correlation 0.999. v4 full decode passed and the popup composite preserved the AAC packets bit-for-bit.
