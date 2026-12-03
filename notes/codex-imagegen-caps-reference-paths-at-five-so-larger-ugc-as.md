---
title: Codex imagegen caps reference paths at five so larger UGC assemblies need traceable reference sheets
tags: ugc, image-generation, reference-conditioning, limits, consistency
project: UGC
agent: codex
confidence: high
created: 2026-10-15
updated: 2026-10-15
---

What: On this Codex host, image_gen rejects referenced_image_paths lists longer than five before rendering, even though its exposed schema does not advertise the cap. A nine-reference UGC assembly hit that guard.
Use when: Room/character assemblies need more than five approved inputs. Pack unchanged canonical images into code-authored labeled reference sheets, then pass those representations with architecture/plan inputs. Keep individual request_refs and a source-to-tile manifest; sheets are packaging, not new canonical designs or unapproved generated intermediates.
Verification: Use native-size, unresampled tiles and compare each pasted tile's decoded RGBA pixels to the canonical source. Preserve source hashes and reference-sheet hashes. UGC/work/lesley-wallace-living-assembly-2026-10-15/pack-references.cjs verified all seven object tiles; four input files then produced the requested images.
Limit: Lossless reference packaging does not imply exact generated scene pixels. Fine motifs, grain, camera geometry and trim can still vary; inspect outputs. The first second-camera view introduced sill brackets and needed a fresh direct-canonical correction.
Evidence: UGC/work/lesley-wallace-living-assembly-2026-10-15/manifest.json, reference-sheets.json, REVIEW.md and request packets req-0020/req-0021.
