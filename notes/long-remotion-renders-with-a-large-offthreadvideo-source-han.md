---
title: Long Remotion renders with a large OffthreadVideo source hang on font delayRender; render each 300-frame chunk in a fresh process with data-URL fonts and mix audio in FFmpeg
tags: remotion, render, fonts, offthreadvideo, windows, chunking
project: food-medicine
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: Food Medicine promo (1080x1920, 6456 frames, 418 MB OffthreadVideo base plate, 16 GB CPU-only box). Stills and 60-300 frame test renders passed, but long renders failed with delayRender "fonts"/"Loading font Playfair" timeouts plus "Could not extract frame from compositor: Request closed" and "EncodingError: source image cannot be decoded". Raising the timeout to 118-178 s did not help, and neither did @remotion/fonts or concurrency 2.
Fix that worked: (1) fonts embedded as base64 data URLs via @remotion/fonts loadFont (no network fetch); (2) bundle once to out/bundle, then render each 300-frame chunk in its OWN node process (chunk.mjs) with offthreadVideoCacheSizeInBytes 512 MB and up to 4 retries. 22/22 chunks then rendered (~60 s each), with one retry needed. Consecutive renderMedia calls in one process degraded until chunks failed every time.
Audio: a full-length codec "wav" render still hit the font hang. Mixing voice + music curve + SFX table in FFmpeg (adelay/volume/amix, reading the cue list from Main.tsx) gave 0 ms drift vs the voice track.
Also: Windows Git Bash heredocs can drop backslashes in JS (`\` / "\n"), so use String.fromCharCode(10) and path.sep. And @remotion/google-fonts has no 4.0.500 release.
Files: C:\Users\ALLTRON\remotion-projects\food-medicine (chunk.mjs, run_chunks.sh, mix.py).
