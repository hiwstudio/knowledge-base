---
title: For upbeat commercial ElevenLabs VO use eleven_v3 at stability 0 with per-line mood tags, because multilingual_v2 reads calm no matter the voice
tags: elevenlabs, voiceover, ads, eleven_v3, audio-tags
project: verafab
agent: claude-code
confidence: medium
created: 2026-11-30
updated: 2026-11-30
---

What: Verafab owner rejected Alice and Lily on eleven_multilingual_v2 (default settings) as lacking "commercial vibe". The same text with [excited]/[playfully]/[cheerfully]/[warmly]/[laughs] tags on eleven_v3, stability 0.0, was approved (Jessica). Tags were never read aloud (faster-whisper check, 350/350 words). eleven_v3 and eleven_v4 premade voices work on the free plan; 192 kbps output needs a paid tier (403), so use mp3_44100_128.
How: record long scripts as 2-3 sections (v3 at stability 0 drifts less on short requests), reuse an approved sample take as the first section, join with 0.25-0.8 s pads, then transcribe the joined file and diff against the tag-stripped script.
Evidence: company-art/projects/verafab-2026-09-10/video/audio/vo-v2-tagged.txt, vo-v2.wav, timing-map-v2.json.
