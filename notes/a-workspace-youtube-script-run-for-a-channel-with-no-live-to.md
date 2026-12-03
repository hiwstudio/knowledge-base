---
title: A workspace YouTube script run for a channel with no live token silently opens a Google sign-in and waits forever, so check the token file first
tags: youtube, oauth, channel-workspace, all-tron, firefox, analytics
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

﻿What: auth.creds(slug), used by pull.py, comments.py, reply.py and upload.py, falls through to flow.run_local_server(port=0) when tokens/<slug>.json is missing. That opens a Google consent page in the default browser and waits forever, so the script looks hung and prints nothing. On 2026-11-22 All Tron's read token had been renamed all-tron.json.expired-2026-09-29 and never replaced, so py pull.py all-tron blocked this way (comments.py would too).
Why: the Testing-mode 7-day expiry renames the token silently and nothing warns anyone. A missing token is a re-login, not an error, so the code asks for one.
Use when: before running any integration script for a channel, check tokens/<slug>.json exists. For public view/like/comment counts and public comments with no OAuth, call videos.list and commentThreads.list with api_key.txt directly (public videos only). To send the sign-in to a specific browser (All Tron's account lives in Firefox), set BROWSER='"C:/Program Files/Mozilla Firefox/firefox.exe" %s' with forward slashes (shlex eats backslashes) and confirm webbrowser.get() resolves to it before running py auth.py <slug>. Read the channel name it prints; the token is whoever signed in.
Evidence: 2026-11-22 session. Two stuck pull.py processes stopped, no token file written, webbrowser.get() returned GenericBrowser with the Firefox path.
