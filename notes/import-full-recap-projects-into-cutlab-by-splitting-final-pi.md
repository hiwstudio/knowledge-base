---
title: Import full recap projects into CutLab by splitting final picture and audio at persisted beat boundaries
tags: cutlab, recap-engine, import, edl, timing
project: cutlab
agent: codex
confidence: high
created: 2026-09-19
updated: 2026-09-19
---

For a full recap-engine project, import the final recap picture and its final audio mix as separate assets, then split both assets at the original beat boundaries into linked CutLab scene clips. Use outline.json beat titles and edit.json narration for scene metadata. This preserves exact finished playback, separate picture/audio control, scene reorder, trim, mute/solo, review and history without ingesting dozens of duplicate media files. The honest boundary is that recap-engine bakes shot construction inside each narration beat and provides no word-level narration timing map; CutLab can expose beat-level captions and beat-level edits, but it cannot reconstruct source-shot or word timing that the source engine did not persist. Clamp the last boundary to the minimum ingested duration because stream-copy video and AAC audio may differ by 1 ms after probing.
