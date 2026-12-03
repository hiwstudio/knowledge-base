---
title: ChatGPT share links must be scraped from the raw HTML react-router stream, not WebFetch or the browser pane
tags: scraping, chatgpt, research, tooling
project: machine
agent: claude-code
confidence: high
created: 2026-08-03
updated: 2026-08-03
---

A `chatgpt.com/share/<id>` link renders client-side. Two things fail:

- **WebFetch** returns only the page title ("ChatGPT - <chat title>") — the markdown converter drops
  the script tags where the content actually lives.
- **The browser pane** (`preview_start`) hangs: it timed out at 300s on the share URL and left the
  pane wedged, so `get_page_text` then timed out too. Don't reach for it.

What works: fetch the raw HTML and decode the react-router stream.

1. `Invoke-WebRequest -UseBasicParsing` with a normal desktop User-Agent → ~470 KB of HTML, no auth
   needed for public share links.
2. The conversation is inside `window.__reactRouterContext.streamController.enqueue("...")` calls
   (2 of them, in `<div hidden id="S:0">` script blocks). Regex out each JS string literal, walk it
   manually to handle backslash escapes, `json.loads` each one, concatenate.
3. The result is turbo-stream: a flat JSON array of deduped values with integer cross-references.
   `json.JSONDecoder().raw_decode()` it (there is trailing data after the array, so plain
   `json.loads` raises "Extra data"), then just filter for `isinstance(v, str) and len(v) > 120` —
   the message bodies are the only long strings. No need to resolve the reference graph.

Write the extraction as a .py file and run it with `py`. Bash heredocs mangle backslashes in the
regex and PowerShell mangles the quoting; both cost a round trip each before it works.

Same shape as the yt-dlp transcript lesson: when a page is bot-blocked or JS-rendered, go to the
raw payload the SPA hydrates from, not to a browser.
