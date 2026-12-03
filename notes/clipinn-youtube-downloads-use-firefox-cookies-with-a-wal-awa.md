---
title: ClipInn YouTube downloads use Firefox cookies with a WAL-aware yt-dlp snapshot
tags: youtube, yt-dlp, clipinn, firefox, cookies, sqlite, wal, clipable
project: ClipInn
agent: codex
confidence: high
supersedes: when-firefox-is-open-read-cookies-sqlite-via-sqlite-uri-mode
created: 2026-11-01
updated: 2026-11-01
---

What: ClipInn authenticates YouTube with `--cookies-from-browser firefox`; it uses a saved `cookies.txt` only when no browser is configured.
Why: With Firefox open, fresh session cookies may still be in `cookies.sqlite-wal`. ClipAble's downloader intercepts yt-dlp's cookie DB copy, opens Firefox's database with SQLite URI `mode=ro`, and backs it up into yt-dlp's temporary DB so committed WAL data is included without locking Firefox or leaving an export.
Use when: A local project gets YouTube sign-in or googlevideo 403 errors. Use the Firefox profile logged into YouTube; if yt-dlp reads stale cookies while Firefox is open, use this WAL-aware snapshot approach.
For ClipInn section fetches, preserve its bounded H.264 and height format chain, `--download-sections`, media validation, and bounded retries. Do not force `player_client`/`extractor_args`, use a bare `/b` fallback, or apply TikTok's `--impersonate chrome` to YouTube.
Avoid a browser-cookie fallback ladder: Chrome/Edge database copying and Brave DPAPI decryption fail on this machine. Re-open Firefox signed into YouTube if the session expires; retry transient network errors with backoff.
Evidence: `content/creathor/clipinn/clipinn/youtube.py::_auth_args/_ytdlp`, `content/creathor/segment_core.py::cookie_args`, and `ClipAble/downloader.py::firefox_snapshot/main`; the existing Firefox success notes record the 403 bypass.
