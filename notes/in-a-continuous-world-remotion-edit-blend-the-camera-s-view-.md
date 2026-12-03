---
title: In a continuous-world Remotion edit, blend the camera's view direction and lift it on long hops, or mid-flight frames stare at the ground and read as a black cut
tags: remotion, three.js, camera, motion-design, technique, gotcha
project: idea-lab
agent: claude-code
confidence: high
created: 2026-12-01
updated: 2026-12-01
---

What: shot-to-shot travel that mixes the look POINT linearly makes the look point pass right under the camera on a long hop (study -> house 50 m away), so the middle frames show only dark ground at night - it reads as a black flash/bad cut.
Fix (motion-lab/src/innkeeper/Innkeeper.tsx shotPose): interpolate the normalised view DIRECTION and look distance instead of the look point; add pos.y += sin(pi t) * min(7, (span-12)*0.12) and dir.y += sin(pi t) * 0.4 * clamp((span-12)/25) for hops longer than ~12 m. Mid-flight now sweeps over the lamplit village - a fly-over, not a blink. Short moves are unchanged.
Also: measure SFX+music against the VO by rendering a voice-free audio stem (composition prop audio:"novo", --codec=wav, needs --gl=angle or it times out) and comparing ebur128 short-term series; the Christmas Short measured 12.6 dB under overall, 8.4 dB at the tightest moment.
Evidence: out/inn/sheet_d0 vs sheet_e0 (22.5 s frame dark ground -> lit dollhouse in the village).
