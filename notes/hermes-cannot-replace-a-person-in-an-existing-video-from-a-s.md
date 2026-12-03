---
title: Hermes cannot replace a person in an existing video from a still
tags: video, face-swap, grok-imagine, capability
project: hermes
agent: hermes
confidence: high
created: 2026-10-02
updated: 2026-10-02
---

What: video_generate can recreate a short clip from a still or reference images, and xAI Imagine edit takes a prompt plus an Imagine-hosted public MP4 only. Neither accepts a local reference video plus a face still and swaps the person while keeping the original motion.
Why: the user asked for reference-video plus identity-image person replacement. The unified tool has no edit surface, no video backend is selected in config, and the xAI edit payload is prompt+video_url with no image input.
Use when: someone asks to change the person in a clip to a person from an image.
Evidence: plugins/video_gen/xai/__init__.py run_xai_video_edit and _mutate_xai_video_async; video_generate tool description says edit/extend is not on the unified surface and no backend is configured.
