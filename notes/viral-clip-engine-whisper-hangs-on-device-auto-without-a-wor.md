---
title: Viral Clip Engine whisper hangs on device=auto without a working NVIDIA driver — force CPU int8 or seed YouTube captions
tags: viral-clip, whisper, windows, warriors-at-war, operator
project: warriors-at-war
agent: grok
confidence: high
created: 2026-08-22
updated: 2026-08-22
---

WHISPER_DEVICE=cpu
WHISPER_COMPUTE=int8

What: Viral Clip Engine whisper hung ~25 min at 8% CPU after 'Transcribing...' on this machine (no nvidia-smi). device=auto never finished 11 min of audio.
Why: faster-whisper auto device can stall when CUDA is missing or broken. Transcript never writes until the iterator completes, so the job looks alive and is not.
Use when: WAW / viral-clip-engine clip run sits on Transcribing with almost no CPU. Kill it, set WHISPER_DEVICE=cpu and WHISPER_COMPUTE=int8, or seed transcript.json from YouTube auto-VTT (word times in <c> tags) then re-run operator mode.
Evidence: dVV0TG0jUR4 Holloway 2026-08-22; audio.wav 659s; first job CPU 81s in 19 min wall; captions yt-captions.en.vtt converted to transcript.json; 2x 1080x1920 clips rendered.
