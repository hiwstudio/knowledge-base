---
title: ClipAble backend jobs can run without UI while keeping notifications quiet
tags: clipable, backend, clipinn, notifications, windows, youtube
project: clipable
agent: codex
confidence: high
created: 2026-11-16
updated: 2026-11-16
---

What: ClipAble can run a YouTube best-moments job directly through the backend without opening the UI; keep its transient job row in running state and call engines.clipinn directly when Telegram delivery was not requested.
Why: The normal queue worker sends a completion message through the project-wide Telegram defaults. ClipInn also pauses to an operator task when its configured scorer has no credits; a reviewed moments.json lets the same pipeline resume.
Use when: The user asks for backend-only ClipAble processing, or the configured scorer is credit-blocked. Keep ClipInn PROJECTS_DIR and DB_PATH under ClipAble\media; if yt-dlp gets WinError 5 on its sandbox temp file, request escalation for that download/render command.
Evidence: The completed backend job rendered four H.264/AAC 1080x1920 MP4s with yuv420p after transcript-based selection and ClipInn state was redirected into the writable ClipAble media directory.
