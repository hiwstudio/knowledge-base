---
title: Ranked Short sources need a watermark and broadcaster check beyond yt-dlp uploader metadata
tags: all-tron, ranking, shorts, sourcing, content-id, audio-qc
project: all-tron
agent: gemini
confidence: high
created: 2026-10-05
updated: 2026-10-05
---

What: Before shelving a ranked Short, check every source for burned-in third-party watermarks and broadcaster origin, not just the uploader name returned by yt-dlp.
Why: ALL TRON RANKED 003 rank 03 (Singer DLS, uploaded by 19Bozzy92) showed an ITALIANSUPERCARVIDEO watermark in the selected window, so the overlay credit "via @19Bozzy92" was probably wrong. Rank 02 came from a Top Gear (BBC) upload, which carries a high Content ID claim risk. Neither problem showed up in metadata; one preview frame per rank revealed the watermark.
Use when: Curating candidate pools for All Tron / WAW ranking Shorts. Prefer original-recorder channels (NM2255, 19Bozzy92 own footage, AutoTopNL). Avoid broadcaster uploads. Pull a preview frame from each default window during candidate screening, before rendering the overlays.
Also: volumedetect max_volume is a sample peak, not true peak. Use ebur128=peak=true when reporting dBTP, and read the Summary block (the first I:/Peak: lines are initial -70/-inf values).
