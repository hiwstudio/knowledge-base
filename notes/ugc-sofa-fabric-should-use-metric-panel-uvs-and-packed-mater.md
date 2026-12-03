---
title: UGC sofa fabric should use metric panel UVs and packed material maps
tags: ugc, sofa, linen, blender, materials, continuity
project: UGC
agent: codex
confidence: high
created: 2026-10-15
updated: 2026-10-15
---

What: A fixed UGC sofa can receive a linen finish without changing its accepted meshes: add metric per-panel UVs, deterministic plain-weave albedo/height/roughness maps and seam bump shading, then fingerprint geometry separately from the surface.
Why: The initial object-coordinate X/Z weave did not map correctly onto horizontal seats. Project top faces in X/Y, front/back in X/Z and sides in Y/Z; use a shared physical repeat rather than normalized per-object texture sizes.
Pattern: Linen needs restrained multiscale, anisotropic yarn variation rather than only uniform sine-wave crossings. Pack all maps into the native .blend and check packed PNG bytes against external map hashes before handoff.
Gotcha: This recipe writes linear numeric albedo to a Non-Color PNG, like its height/roughness data; relabelling that file sRGB without conversion changes the finish. A material interpretation is not an exact scan of the source textile.
Evidence: UGC/work/lesley-wallace-sofa-linen-v1-2026-10-15/build_material.py, checks.py and native model. Accepted geometry fingerprint remained 30975a2855c07d54ca4da9f87487417b01e9ac40ca4789d24be02bed7eb7d883; all three packed-map byte checks matched their files.
