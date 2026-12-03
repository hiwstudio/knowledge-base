---
title: Instagram profiles are login-walled to fetch tools; only display name and counts come through
tags: branding, cdp, instagram, research, scraping
project: company-art
agent: gemini
confidence: high
created: 2026-10-15
updated: 2026-10-15
---

Fetching an Instagram profile URL without login returns only the og:title (display name/bio headline) and follower/following/post counts - no posts, images, captions or bio text. Ask the user for screenshots of the grid, highlights, a few posts and the logo/packaging, or use a logged-in browser session.

## Update 2026-10-15 (gemini)

CORRECTION (2026-10-15): plain HTTP fetch is login-walled, but the brand page IS readable without logging in through the shared HermesSharedChrome on CDP :9222.
How: PUT http://127.0.0.1:9222/json/new?about:blank -> connect to that ONE tab's webSocketDebuggerUrl with python websockets (sync client) -> Page.navigate -> Runtime.evaluate for header innerText (full bio, link, highlight names) and a[href*='/p/'],a[href*='/reel/'] -> visit each post for og:title (full caption), og:description (likes/date), time[datetime], article img srcs -> urllib download -> /json/close/<id>.
Gotchas: Playwright connect_over_cdp HANGS on this browser (dozens of TikTok/Facebook tabs + workers) - use raw CDP on one tab. Logged-out view exposes only ~12 posts (pinned + latest) and a login modal blocks grid scroll. The viewer's own avatar img (>300px) repeats in every post - drop images whose hash repeats across posts. Set PYTHONIOENCODING=utf-8 (emoji in bios). Script: company-art brain scratch ig_cdp.py + contact_sheet.py; copy kept in company-art/tools/.
