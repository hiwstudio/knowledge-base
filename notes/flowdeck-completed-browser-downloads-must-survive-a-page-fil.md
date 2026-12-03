---
title: FlowDeck completed browser downloads must survive a page File read failure
tags: flowdeck, video, download, recovery, permissions
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: FLOWDECK VIDEO 1.0.0 log at C:/Users/ALLTRON/Downloads/flowdeck-video-log.json discovered two completed outputs but failed reading its browser download through a hidden page File; fallback then lost its tile identity and timed out HOVER. Do not infer zero download from zero save receipts.
Why: The original HTTPS player route returned a URL and forced acquisition through a disk-backed File. That File read produced NotReadableError after the browser had downloaded the video. The precise browser permission/snapshot cause is not established.
Use when: Recover the durable browser ticket instead of discarding it or regenerating. Version 1.0.1 fetches selected tile/player bytes while mounted and reads completed local downloads in the worker with file URL permission; transfer owned chunks, cache bytes and verify final writes. Explicit clip reselection must clear old download/editor bindings and must not discard cached bytes/write intents.
Evidence: Existing staging MP4 751ad6ff-8f41-452a-aeee-0d08d9b894ea.mp4 is 911050 bytes, SHA256 a2e5e22dbc0ef02f5ada265fd019f785a0a32afd456ee5e5ec4eaea998cc2dcf, 360x640 H.264, duration 6.016 sec; ffprobe and full ffmpeg decode succeeded. 29 simulated production-code tests pass, including ticket preservation, old ticket recovery and worker-restart chunk transfer. Live 1.0.1 browser saving still needs owner acceptance; no Computer Use was used. All 31 image-extension file hashes remain unchanged.
