---
title: A valid YouTube upload-only token can fail channel identity reads with insufficient scopes
tags: youtube, oauth, upload, scopes, verification
project: channel-workspace
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

What: A valid YouTube upload-only OAuth token can return 403 insufficientPermissions on channels.list(mine=True); this is not proof the login failed or connected the wrong account.
Why: youtube.upload permits uploads and thumbnail setting, but does not grant arbitrary account/status reading. Keep separate read-only and write tokens; do not automatically broaden scopes or send the owner through the same login again.
Use when: Confirm the owner selected the intended channel, keep a scoped upload private when the channel requires it, save videos.insert response immediately, and compare response snippet.channelId with the expected channel before later operations. Use separately authorized read credentials for videos.list verification; explicitly mark unavailable readback instead of claiming persistence from a sent flag.
Evidence: All Tron reauthorization 2026-10-10 saved successfully; subsequent upload-only channels.list returned HTTP403 insufficientPermissions. Channel upload wrapper records insertion receipt before thumbnail/readback work, so a later failure cannot trigger blind duplicate upload.
