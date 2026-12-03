---
title: CutLab microphone WebM uploads must use MIME-aware asset classification
tags: cutlab, audio, recording, webm, ingest
project: CutLab
agent: codex
confidence: high
created: 2026-09-22
updated: 2026-09-22
---

Browser MediaRecorder commonly emits audio/webm, but .webm is also a video container. CutLab upload classification must honor multipart UploadFile.content_type starting with audio/ before falling back to extension mapping; otherwise voice takes enter the video ingest path and fail proxy generation. The Media UI records Opus/WebM with echo cancellation, noise suppression, and AGC, then sends the resulting File through the same durable upload/ingest path as ordinary audio.
