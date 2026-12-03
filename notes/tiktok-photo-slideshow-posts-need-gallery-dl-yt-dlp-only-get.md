---
title: TikTok photo/slideshow posts need gallery-dl, yt-dlp only gets the audio
tags: gallery-dl, tiktok, video-pipeline, windows, yt-dlp
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

TikTok photo/slideshow posts (URL contains /photo/) cannot be downloaded by yt-dlp: it routes /photo/ to the generic extractor (Unsupported URL), and even via the /video/ path it only fetches the slideshow audio as mp3 plus 2 cover thumbnails, never the images. Use gallery-dl instead: 'py -m gallery_dl -D <dir> <photo-url>' grabs all N images + the audio. Separately, yt-dlp 2026.07 on py3.14 reports curl_cffi impersonate targets unavailable even when curl_cffi 0.16 imports and impersonates fine standalone.

## Update 2026-08-04 (claude-code)

When collecting gallery-dl output on Windows by diffing a dir with Path.rglob()/is_file(), its default filenames (~200 chars, full post caption) plus the absolute path exceed the 260-char MAX_PATH limit, so is_file() silently returns False and the files vanish from results (and rmtree/rm can't delete them either). Fix: force short names with gallery-dl -f '{id}_{num:>02}.{extension}'. Same root cause makes stuck long-path dirs removable only via PowerShell Remove-Item -LiteralPath '\?\<abspath>'.
