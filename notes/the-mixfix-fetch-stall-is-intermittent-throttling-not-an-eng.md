---
title: The MixFix fetch stall is intermittent throttling, not an engine bug - identical argv times out and succeeds minutes apart, so retry the chunk instead of hunting code
tags: mixfix, yt-dlp, throttling, debugging, method, networking, bugfix
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-31
updated: 2026-08-31
---

Corrects my own earlier conclusion. Investigated 2026-08-31 on JRE #2546.

THE CLAIM I MADE AND THEN DISPROVED: "the engine's verbatim command works by hand in 42s
but times out at 300s inside the engine, so there is an engine-side bug in the fetch path."
That looked airtight across several trials. It was wrong.

HOW IT FELL APART. I bisected the whole path and every component passed in isolation:
  the exact yt-dlp command, by hand ......... 46-61s, rc=0
  Popen + tempfile.TemporaryFile + DEVNULL .. 46s, rc=0   (the engine's process setup)
  _wait_with_progress watchdog .............. 46s, rc=0   (the engine's own waiter)
  src._ytdlp(...) directly .................. 303s TIMEOUT
  the SAME window, standalone, minutes later . 61s, rc=0
Then I captured the engine's argv and kwargs and diffed them against the hand-run that
worked: BYTE IDENTICAL, including cookies, format selector, downloader-args and the
TemporaryFile handles. Same machine, same session, same window, opposite outcomes. The only
variable left is TIME.

CONCLUSION: YouTube's throttle on this egress is INTERMITTENT at minute scale. An identical
range request stalls to zero on one attempt and completes on the next. Any A/B where the
two arms are separated in time will manufacture a false "component X is broken" result —
which is exactly the trap I fell into twice (first blaming the network, then the engine).

THE ACTUAL FIX is patience, not a code hunt: per-chunk retry in _fetch_chunked
(CHUNK_ATTEMPTS=4, CHUNK_BACKOFF_S=45 widening), and completed chunks are kept on disk and
skipped on retry so a window that is half paid for is never thrown away. Test:
test_a_chunk_retries_and_keeps_what_already_landed. 222 tests green.

METHOD RULE FOR NEXT TIME: before concluding "component X is broken" on a flaky network,
run the arms INTERLEAVED (A,B,A,B) rather than sequentially, or diff the actual argv first.
Diffing argv would have ended this in one step instead of six. When the argv matches and the
outcome differs, the environment changed — stop reading code.
