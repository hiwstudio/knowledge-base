---
title: A metrics pipeline that prints rows before writing them will silently stop recording - and a dead refresh token that raises instead of re-authing takes every script with it
tags: analytics, measurement, bugfix, oauth, youtube, encoding
project: channel
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-08-25
---

Found 2026-08-25 investigating a YouTube channel whose views collapsed. The investigation was
delayed by the measurement layer itself having failed silently in two ways.

1. PRINT BEFORE WRITE. pull.py built rows, printed them, then appended to CSV:

     for r in new: print(f"... {r['title'][:48]}")   # <- crashed here
     ...
     csv.DictWriter(f, fields).writerows(new)        # <- never reached

   One emoji in a video title + a cp1252 Windows console = UnicodeEncodeError after every API call
   was spent and before a single row was written. The log had silently recorded NOTHING for 18 days
   while the command appeared to "run". Order the side effect before the cosmetics, or the cosmetics
   become a data-loss bug. Fix: sys.stdout.reconfigure(encoding="utf-8", errors="replace").

2. A DEAD REFRESH TOKEN THAT RAISES. auth.creds() did:

     if c and c.expired and c.refresh_token:
         c.refresh(Request())          # RefreshError: invalid_grant -> propagates
     elif not c or not c.valid:
         ...browser flow...

   The re-login branch is unreachable exactly when it is needed. Every caller (pull, comments,
   reply, upload) routes through creds(), so one expired token took the whole integration down -
   and the interactive `auth.py <slug>` meant to FIX it failed the same way. Catch RefreshError,
   move the stale token aside, fall through to the flow.

General lesson: measurement code fails closed and quietly, so nobody notices until the thing it was
supposed to measure goes wrong. Both bugs surfaced only because a real incident forced someone to
read the data. Check that metrics code writes before it formats, and that its auth can recover
without a human editing files.
