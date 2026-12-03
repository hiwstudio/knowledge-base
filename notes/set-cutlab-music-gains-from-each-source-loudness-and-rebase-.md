---
title: Set CutLab music gains from each source loudness and rebase on live user edits
tags: cutlab, music, ducking, throughcut
project: throughcut
agent: codex
confidence: high
created: 2026-09-27
updated: 2026-09-27
---

What: Match CutLab background cues by measured source LUFS, not one shared gain number; Controlled Pressure measured -13.93 LUFS and Quiet Weight -22.34 LUFS, so -23 dB and -15 dB clip gains put both near -37 LUFS under ~-22 LUFS JRE dialogue.
Why: Equal gain settings on source tracks with an 8 dB loudness difference make a chapter change jump in apparent music volume. CutLab's `duck` op can set separate music tracks to different gains beneath voiceover while preserving dialogue clips.
Use when: Scoring a speech-led CutLab edit with multiple local cues. Leave deliberate silence at the hook/turn, render exact previews at music joins, and keep unreviewed library cues as review-draft assets until someone actually listens.
Evidence: Throughcut Tyson project proj_mjpq2djo revision 22 has two music tracks and four clips; EDL validates with zero warnings, five exact previews finished. During this edit the user independently removed an image in revision 19, so the agent read the new head and preserved that change before committing music.
