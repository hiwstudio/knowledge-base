---
title: Recap Engine anti-Content ID transform: mute film audio, mirror alternate sub-cut shots, speed-fit before loop
tags: content-id, copyright, editing, recap-engine, recap-method
project: recap-engine
agent: hermes
confidence: high
created: 2026-09-09
updated: 2026-09-09
---

What: Implemented the "movie recap method" editing rules into recap-engine (2026-09-09). New config knobs: MUTE_FILM_AUDIO=1 (film audio silenced under narration - audio is Content ID's strongest fingerprint), FLIP_ALTERNATE_SHOTS (hflip every second sub-cut shot; auto-ON under movierecap profile), FIT_BY_SPEED=1 (slow setpts up to 1.25x instead of looping short footage). His 3s-cut + keep-alternate rule is what _shot_list stride sampling already does.

Why: The method's measured public datapoint - the same edited recap survived Content ID at ~37s and was struck at ~1:23. Mute + drop-half + mirror is the transform that passed.

Use when: any movie recap run for publication; short cuts should also stay well under ~1:20 of continuous transformed footage.

Evidence: synthetic-source verification (flip changed output, mute removed bed, 12s->14s speed-fit rendered 336 frames no loop); test_defaults + test_direction pass. Trade-off: muted bed lowers LRA vs the 2.9-3.2 LU standard - accepted for copyright safety.

## Update 2026-09-09 (grok)

What: Mute must be ffmpeg linear volume=0 (samples silenced). volume=0dB is unity gain and played the film at full level. The 3s rule is keep/drop every other clip (_copyright_shot_list), NOT the pacing stride. Coverage counts usable (half) seconds so it gathers ~2x narration. Extra suite on movierecap: flip remaining, zoom 1.08, mild eq. Never loop when drop-alternate is on.

Why: Audio is Content ID's strongest fingerprint; a 0dB suffix inverted the mute. Stride sampling kept ~91% of the film. His public test survived at ~37s and was struck at ~1:23 - a long recap can still be claimed.

Use when: any movie recap (RECAP_PROFILE=movierecap). After changing flags, delete footage/ segments/ recap.mp4 recap.json. Run python test_copyright.py.

Evidence: test_copyright.py ffmpeg volumedetect: linear 0 -> -91 dB, 0dB -> -21 dB (unchanged sine). Coverage test: 10s VO + 12s scene extends to >=20s span.

## Update 2026-09-09 (grok)

What: ffmpeg select+setpts does not shorten the container when audio stays full-span; the muxer freezes the last frame to fill. Invisible Man first rebuild: keep-ratio 1.0, 12 freeze_start. Fix: trim+concat the kept 3s shots + anullsrc. Beat 0 54s -> 27.0s, footage mean_volume -91 dB. Second rebuild keep-ratio median 0.53.

Why: aselect/select timebases after -ss did not drop together. Duration followed the longer (audio) stream.

Use when: assembling movie recaps with DROP_ALTERNATE_SHOTS. Probe foot_*.mp4 duration vs source span; it must be ~0.5, not 1.0.

Evidence: second Invisible Man assemble 17.6 min, keep min/median/max 0.40/0.53/0.77, footage -91 dB, recap VO -18.7 dB. freeze_start 12 vs 16 on the previous recap - same dark-water/empty-room regions, source-static not pad-freeze.

## Update 2026-09-09 (grok)

What: Flip is one orientation per source scene, not every 3s keep. A locked 20s shot of a person on the left must not jump right/left every clip. Consecutive scenes still alternate; the same scene later keeps the same flip. Registry is scene-start time, assigned in assemble order.

Why: Owner watching Invisible Man-style holds: flipping every other 3s keep reads as the camera swapping sides, not as a copyright transform.

Use when: FLIP_ALTERNATE_SHOTS / movierecap. Test: test_one_flip_per_locked_scene in test_copyright.py.

Evidence: pieces from a 20s single scene all share one flip; scene 10s vs 40s alternate and stay put on re-query.
