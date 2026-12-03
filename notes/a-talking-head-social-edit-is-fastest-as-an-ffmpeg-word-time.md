---
title: A talking-head social edit is fastest as an ffmpeg word-timestamp cut plus one Remotion overlay pass with word-synced graphic steps
tags: captions, cutlab, editing, ffmpeg, remotion, talking-head, tiktok
project: smart-system-guy
agent: claude-code
confidence: high
created: 2026-11-29
updated: 2026-12-03
---

What: Cut the raw talk with ffmpeg from faster-whisper word timestamps (keep ranges in story order, squeeze gaps > 0.4 s, 15-20 ms audio fades per join, alternate punch-in scale per piece to hide jump cuts). Then render ONE Remotion composition with OffthreadVideo of the cut plus captions and overlays from an edit JSON whose times are written as source anchors ("@m123.4" / "@f12.3") and mapped to output time.
Why: A 15-minute ramble becomes a 2:29 cut with only one re-encode, and every graphic stays locked to the spoken word even after the keep list changes. Flow/list graphics that appear all at once read static for 15 s; triggering each step on its spoken word (an "at" list of anchors) keeps the frame alive.
Gotchas: Studio ?frame= URLs need wait_until="load" in Playwright (networkidle never fires because of the HMR socket). Mix music in the ffmpeg master pass, not in the composition, so a no-music variant costs nothing. Patch a short range by rendering --frames plus an audio-only --codec=wav render, then overlay with enable=between(t,...) instead of re-rendering 25 min. Remotion temp asset dirs (115 MB each) leak per render; delete the ones holding your base file's exact byte size.
Evidence: Smartsystemguy drafts/video-01-first-talk (work/build_edit.py, plan_v1.py, master.py), 2026-11-29.

## Update 2026-12-03 (claude-code)

## Update 2026-12-03 (claude-code)

Now a reusable engine: CutLab `engines/talk-edit` (`scripts\engine.ps1 talk new|transcribe|preview|jointest|cut|render|master`). Use it instead of copying the Smartsystemguy work/ scripts. Replaying the Video 01 plan through it reproduced the original 65-piece cut exactly, with 9,513 frames, -14.9 LUFS and SSIM 0.997 against v2. A fresh whisper run of the preview can hear new mis-hears (it gave "v4" for "MP4"), so add a PHRASE_FIXES entry after reading preview.txt every time.
