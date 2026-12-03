---
title: Throughcut TikTok uploads should reuse the established port 9401 CDP native chooser workflow
tags: throughcut, tiktok, cdp, user-preference, workflow
project: channel-workspace
agent: codex
confidence: high
created: 2026-10-18
updated: 2026-10-18
---

What: Throughcut TikTok owner explicitly wants the established workspace/scripts/tiktok-cdp-pilot.cjs workflow on dedicated port 9401 for uploads, rather than replacing it with Windows Computer Use or the in-app browser.
Why: This account-specific page-level CDP/native chooser flow already worked; sandbox loopback EACCES and native URL-detection failures do not establish that the host helper is unavailable.
Use when: An authorized TC upload is requested. Verify browser.ps1 Check ownership and visible @throughcut_ identity; use observed DOM controls through the existing helper with normal host escalation, verify exact caption, checkpoint once, and inspect Studio/playback.
Evidence: Owner correction 2026-10-18 in TC TikTok chat; Snowden submission accepted as post 7697956043157949718 using existing helper. Initial state under review, not yet public verification. Instructions saved in Tiktok/throughcut/AGENTS.md.
