---
title: ClipAble TikTok is a From button; impersonate chrome never touches YouTube yt-dlp
tags: clipable, tiktok, yt-dlp, impersonate
project: clipable
agent: hermes
confidence: high
created: 2026-09-21
updated: 2026-09-21
---

What: ClipAble From=YouTube|TikTok. TikTok URLs get yt-dlp --impersonate chrome and no Firefox cookies. YouTube URLs keep MixFix cookies, no impersonate. Submit rejects a mismatched host. clipinn youtube._auth_args is the only download fork.
Why: TikTok JS challenge needs chrome impersonation. Putting that on YouTube would change the working MixFix contract.
Use when: adding hosts to ClipAble, or tempted to add --impersonate globally.
Evidence: clipinn tests/test_smoke.py test_ytdlp_command_shape; ClipAble url_ok_for_source tests. Live restart 2026-09-21.
