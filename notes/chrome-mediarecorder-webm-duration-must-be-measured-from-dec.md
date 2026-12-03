---
title: Chrome MediaRecorder WebM duration must be measured from decoded audio
tags: cutlab, audio, recording, webm, ingest
project: CutLab
agent: codex
confidence: high
created: 2026-09-22
updated: 2026-09-22
---

Chrome MediaRecorder Opus/WebM can omit format and stream duration even though the audio decodes correctly. CutLab ingest must fall back to decoded PCM length: mono s16le sample bytes / 2 / sample rate. Store duration_ms in waveform metadata and update the asset row before the add_asset EDL op. This also lets failed jobs resume from existing probe/waveform checkpoints; if older peaks lack duration_ms, decode once for the fallback.
