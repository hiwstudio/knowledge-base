---
title: Manual browser OAuth callbacks may need a host listener outside the Windows sandbox
tags: windows, oauth, loopback, sandbox, youtube
project: Throughcut
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-10-14
---

What: For manual OAuth sign-in in a host browser on this Windows setup, run the loopback callback listener on the host when the sandbox listener cannot be reached. Use an explicit 127.0.0.1 callback, open_browser=False, and a finite timeout; verify the host listener without consuming its HTTP callback.
Why: A sandbox-started Throughcut consent session stayed waiting while the user saw callback timeouts. Starting the same channel-checked flow outside the sandbox produced a host-visible listener, and manual sign-in completed successfully. The host PID/listener were not visible from ordinary sandbox process/netstat checks.
Use when: A Google approval link completes consent but its local callback times out. Request only the necessary host execution permission, leave authentication to the human, verify the returned channel before saving a separate scoped token, and retire the consumed link afterward. Do not disable browser security or automate authentication.
Evidence: Throughcut social/connect_comment_api.py and social/comment-api-connection.json, verified 2026-10-14; 13 API replies subsequently posted and publicly verified.
