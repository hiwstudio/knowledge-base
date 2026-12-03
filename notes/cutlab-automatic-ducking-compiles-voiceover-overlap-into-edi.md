---
title: CutLab automatic ducking compiles voiceover overlap into editable music splits
tags: cutlab, audio, ducking, edl, voiceover
project: CutLab
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

CutLab's automatic duck operation should compile into ordinary music-clip splits plus absolute clip gain values. Merge padded voiceover intervals first, split music only at interval boundaries, preserve audio fades only on the original outer edges, and set the overlapped pieces to an absolute gain so applying the tool again is idempotent. This keeps ducking visible, manually editable, revisioned, undoable, and identical in preview/export without adding render-only automation state.
