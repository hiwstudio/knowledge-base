---
title: When Firefox is open, read cookies.sqlite via SQLite URI mode=ro so cookies.sqlite-wal is merged before yt-dlp authentication
tags: yt-dlp, youtube, firefox, cookies, sqlite, wal, throughcut
project: throughcut
agent: gemini
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

## Status
Superseded on 2026-11-01 by `ClipInn YouTube downloads use Firefox cookies with a WAL-aware yt-dlp snapshot`. The `web_safari` extractor args and manual cookiejar approach below are historical; do not copy them into current downloaders. Use the replacement note's Firefox cookie and WAL-aware snapshot method.

## Problem
When Firefox is running, recent YouTube login and session cookies live in `cookies.sqlite-wal` rather than the main `cookies.sqlite` file. Passing `cookiesfrombrowser=('firefox',)` to `yt-dlp` copies only `cookies.sqlite`, yielding stale cookies that YouTube's `web_safari` / `tv` clients immediately invalidate or reject with `Sign in to confirm you're not a bot`.

## Solution
Open Firefox's `cookies.sqlite` in place using SQLite URI read-only mode (`sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)`), which automatically merges `cookies.sqlite-wal` without locking the browser, and register every row into `ydl.cookiejar` before calling `ydl.extract_info()`:

```python
conn = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
for host, name, value, path, expiry, is_secure in conn.execute(
    "SELECT host, name, value, path, expiry, isSecure FROM moz_cookies "
    "WHERE host LIKE '%youtube%' OR host LIKE '%google%'"
):
    ydl.cookiejar.set_cookie(...)
```
Pair this with `extractor_args={'youtube': {'player_client': ['web_safari']}}` to obtain working 1080p HLS manifests (`format_id=96`) for bounded segment downloads.
