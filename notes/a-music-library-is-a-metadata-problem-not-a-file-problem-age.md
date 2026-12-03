---
title: A music library is a metadata problem not a file problem - agents cannot hear MP3s so an unindexed track is invisible
tags: assets, audio, licensing, method, music, pipeline, video
project: assets
agent: claude-code
confidence: high
created: 2026-09-06
updated: 2026-09-06
---

Built C:\Users\ALLTRON\assets\music\music.py on 2026-09-06 after the hub README had
flagged the empty music library as a blocker since 2026-08-20.

THE INSIGHT: dropping 80 MP3s in a folder does not solve "music that fits the content".
An agent mid-pipeline cannot listen to them - it sees filenames. Without mood metadata
it grabs whatever sounds plausible and you get exactly the mismatch you were escaping.
So the library is library.json (moods, energy 1-5, bpm, arc, loopable, license,
attribution) with mood folders as storage, not the other way round.

THE SAME STRING DOES DOUBLE DUTY. The brief derived from the script/timing-map
([mood], [tempo], [instrumentation], [energy arc], [duration], no vocals) is both the
`find` query and the `gen` prompt. One artifact, two tiers.

THREE TIERS, NEVER BLOCKS: library hit -> near-miss + ffmpeg `fit` (loop/trim to exact
runtime) -> generate. Generated tracks get registered back, so tier 3 fires less often
every video. That compounding is the whole point of the design.

MEASURED CONSTRAINTS:
- ElevenLabs Music API is PAID-ONLY. This account: tier free, 9994/10000 chars used.
  POST /v1/music -> 402 {"code":"paid_plan_required","message":"Music API is not
  available for free users"}. /v1/user/subscription is the cheap way to check tier
  before spending a call. `gen` catches the 402 and prints a web-UI brief instead of
  failing - same user-operated pattern as the existing ElevenLabs voiceover flow.
- ffmpeg on PATH is ImageMagick's 4.2.3. The usable build is the WinGet Gyan 8.1 at
  %LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg.Essentials_*\ffmpeg-8.1-*\bin.
  music.py resolves that explicitly rather than trusting PATH.
- `-stream_loop -1 -i in -t DUR` + afade in/out fits a short track to any runtime.
  Verified: 7.51s source -> 25.0s output. Seam is audible unless the track is marked
  loopable, so `fit` warns when it loops a non-loopable track.

Wired into remotion-hub/README.md and video-director/references/asset-routing.md so
every pipeline reaches for the library before generating.

## Update 2026-09-06 (claude-code)

Built C:\Users\ALLTRON\assets\music\music.py on 2026-09-06 after the hub README had
flagged the empty music library as a blocker since 2026-08-20. Seeded 24 tracks.

THE INSIGHT: dropping 80 MP3s in a folder does not solve "music that fits the content".
An agent mid-pipeline cannot listen to them - it sees filenames. Without mood metadata
it grabs whatever sounds plausible and you get exactly the mismatch you were escaping.
So the library IS library.json (moods, energy 1-5, bpm, arc, loopable, license,
attribution); mood folders are just storage.

THE SAME STRING DOES DOUBLE DUTY. The brief derived from the script/timing-map
([mood], [tempo], [instrumentation], [energy arc], [duration], no vocals) is both the
`find` query and the `gen` prompt. One artifact, two tiers.

THREE TIERS, NEVER BLOCKS: library hit -> near-miss + ffmpeg `fit` (loop/trim to exact
runtime) -> generate. Generated tracks register back, so tier 3 fires less often every
video. That compounding is the whole point.

SOURCING, MEASURED (this is the part that saves the most time):
- INCOMPETECH IS THE ONLY SCRIPTABLE SOURCE, and it is excellent. It publishes
  https://incompetech.com/music/royalty-free/pieces.json - 1442 tracks with feel, bpm,
  instruments, length, description - and serves MP3s directly from
  .../music/royalty-free/mp3-royaltyfree/<filename>. 22 distinct `feel` values (Dark 419,
  Grooving 374, Relaxed 353, Mysterious 261, Suspenseful 102...) map straight onto a mood
  taxonomy. Select on feel, never on filename. All CC-BY 4.0.
- Pixabay -> 403 bot-blocked. Uppbeat -> connection refused. Both need a logged-in
  browser; cannot be scripted. They are the no-attribution sources, so they are worth
  doing by hand.
- OPENVERSE IS A LICENSING TRAP. api.openverse.org/v1/audio works, but its Jamendo music
  results are mostly by-nc-nd - NonCommercial AND NoDerivatives, i.e. illegal in a
  monetized edit. Always pass license=by. There is zero CC0 music on it.
- ElevenLabs Music API is PAID-ONLY. This account: tier free, 9994/10000 chars used.
  POST /v1/music -> 402 paid_plan_required. Check /v1/user/subscription first - it is the
  cheap way to learn the tier without spending a call. `gen` catches the 402 and prints a
  web-UI brief instead of failing, matching the existing user-operated voiceover pattern.

TUNING LESSON: naive feel-matching for "tense" returned 8/8 Eerie horror cues - haunted
house, not "stakes rising before a reveal". Penalising Eerie+Mystical by -3 surfaced
Smoking Gun / Overriding Concern / Invariance instead. Mood taxonomies need negative
weights, not just positive ones.

CC-BY NEEDS A PUBLISH-TIME HOOK or the obligation is silently dropped: `music.py credits
<ids>` emits the description block. Kevin MacLeod tracks have real endings so none are
loopable; `fit` warns when it loops a non-loopable track (verified 168s -> 300.0s).

ffmpeg on PATH is ImageMagick's 4.2.3; the usable build is WinGet Gyan 8.1 at
%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg.Essentials_*\ffmpeg-8.1-*\bin.
music.py resolves it explicitly rather than trusting PATH.

Wired into remotion-hub/README.md and video-director/references/asset-routing.md.
