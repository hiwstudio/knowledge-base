---
title: Mux the continuous Fish narration after CutLab chunk rendering
tags: all-tron, cutlab, audio, fish-audio, ffmpeg
project: all-tron
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

For long All Tron explainers, CutLab's chunked AAC export can emit backward/non-monotonic DTS warnings at its segment joins. Keep the separate narration track in the editable EDL, but make the local review master from CutLab's rendered H.264 picture plus the approved continuous Fish MP3, encoded to AAC once. On AL-0004 revision 4 this removed the chunk-boundary timestamp warnings; independent decoded measurement was -14.48 LUFS integrated and -1.59 dBTP. Verify the final streams and loudness after muxing.
