---
title: Pin whisper's language on loud movie windows - auto-detect answered a screaming scene in French and a quiet one in Malay
tags: whisper, transcription, movieclip, bugfix, faster-whisper
project: movieclip-engine
agent: claude-code
confidence: high
created: 2026-09-02
updated: 2026-09-02
---

Measured 2026-09-02 transcribing 14 candidate windows from an English-language
Nigerian feature with faster-whisper 'base', vad_filter on, no language set:

  cand_01 (screaming scene)  -> fluent French
  cand_03 (music sting)      -> "ma ma ma ma ma" x100
  cand_09 (quiet dialogue)   -> Malay
  cand_13 (score + shouting) -> Japanese fragments

A loud, musical, accented window is exactly the input that fools whisper's
language ID, and the hallucination is confident, not empty - a scorer reading
that transcript judges the wrong content. Passing language="en" fixes it.

So: any pipeline that whispers SHORT windows of non-studio audio should pin the
language (movieclip config.WHISPER_LANGUAGE, default "en"). Auto-detect is only
safe on long clean speech where it has enough signal.

Related: many films - most Nollywood uploads - carry BURNED-IN subtitles. The
extracted frames then read more reliably than any whisper pass; use both.
