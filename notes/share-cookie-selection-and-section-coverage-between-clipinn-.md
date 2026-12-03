---
title: Share cookie selection and section coverage between ClipInn and MixFix
tags: clipinn, mixfix, youtube, segments
project: creathor
agent: codex
confidence: high
created: 2026-09-28
updated: 2026-09-28
---

What: ClipInn and MixFix import one sibling segment_core.py for browser-first cookies and ffprobe stream coverage.
Why: ClipInn previously checked video presence and audio alignment but could cache a file whose video itself ended early; separate auth choices also drifted.
Use when: changing YouTube authentication, validating a fresh section, or accepting a cached segment in either editor.
Evidence: MixFix full suite 226 passed; ClipInn full suite 27 passed; imports from each project root resolve to the same C:\Users\ALLTRON\content\creathor\segment_core.py.
