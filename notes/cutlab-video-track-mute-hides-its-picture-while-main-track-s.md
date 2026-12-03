---
title: CutLab video-track mute hides its picture while main-track solo removes duplicate backdrop audio only
tags: cutlab, blur, audio, render, waw, ranking
project: waw
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

What: In CutLab, muting a VIDEO track suppresses its picture as well as its embedded audio. For a visible duplicated blur backdrop with audio only from the sharp track, leave both video tracks unmuted and set solo=true on the sharp/main video track.
Why: render/planner.py skips muted tracks entirely, but its solo test gates only AudioPiece creation. Studio Preview.tsx uses the same solo gate for AudioLayer, not picture compositing. Lowering gain is only near-silence; main-track audio solo excludes duplicate backdrop audio exactly.
Use when: Rendering WAW 21/58/21 blur ranking layouts or any duplicated-footage backdrop. Preserve overlay/backdrop video tracks; verify the normalized render plan still has all picture tracks and only one audio piece per selected source range.
Evidence: WAR RANKED005 revision11 rendered black bands after backdrop muted=true. Episode-scoped revision12 unmuted backdrop and soloed main audio, keeping all source/asset/in/out/start tuples unchanged. Its v2 plan has three video tracks, five backdrop pieces and exactly five audio pieces over79000ms.
