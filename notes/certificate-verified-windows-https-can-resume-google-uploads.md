---
title: Certificate-verified Windows HTTPS can resume Google uploads when Python TLS fails
tags: youtube, upload, windows, ssl, recovery
project: all-tron
agent: codex
confidence: high
created: 2026-10-16
updated: 2026-10-16
---

What: Windows curl8.21 Schannel resumed an existing owner-authorized YouTube upload when Python3.14 requests/httplib2 failed with DNS, SSLEOF and google.auth TransportError; native Google HTTPS checks still worked.
Use when: First verify that certificate-checked native curl reaches the same Google endpoints while the Python transport fails. This is an observed transport-specific recovery, not a claim to know the underlying TLS/DNS cause.
How: A channel-owned httplib2-compatible adapter can use curl--compressed with normal certificate verification, HTTPS-only and no redirects. Pass private URLs/Authorization headers in a child environment and bodies through stdin, never credentials in argv/temp files. Catch TransportError as well as ordinary network errors.
Recovery: Keep the original resumable_uri/progress and query its acknowledged range before sending more chunks; never restart videos.insert when a session/receipt exists. Decode compressed API replies before JSON parsing, and save insertion receipt before thumbnail work.
Evidence: AL-0009 Roadster resumed at39,845,888bytes and completed as5COa2pZTS9M on the verified All Tron channel; selected thumbnail subsequently confirmed, one upload-log row. scripts/windows-https.py and youtube-upload-receipt.json retain non-secret implementation/evidence.
