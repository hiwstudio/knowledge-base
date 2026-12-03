---
title: Selected YouTube HLS downloads must pin original audio language rather than trust the highest-resolution default
tags: youtube, hls, audio, language, throughcut
project: throughcut
agent: codex
confidence: high
created: 2026-10-19
updated: 2026-10-19
---

What: On JRE1361, highest-resolution301-0 HLS had language=null and its audio did not match original English speech. An explicit en-US (original) AAC format93-12 produced the expected dialogue.
Why: Available YouTube HLS formats can include auto-dubs; height and a valid video picture do not establish the spoken track. The wrong track's language was not conclusively established.
Use when: Inspect format language/format_note, pin the required original language, and test a short phrase/language sample before fetching long bounded windows. If picture/audio use different formats, preserve each measured HLS source origin independently and map separate audio seeks in the EDL.
Evidence: channel/channels/throughcut/content/production/jre-1361-fravor-tic-tac-encounter/research/format-language-audit.json, selected-original-audio-format.json, both source-range-provenance files and qa/original-english-pilot-check.json. The initial1080 picture was retained; its default audio excluded. No full episode download.
