---
title: UGC room placement should instance approved Blender collections instead of moving child meshes
tags: ugc, blender, continuity, geometry, room, instances
project: UGC
agent: codex
confidence: high
created: 2026-10-15
updated: 2026-10-15
---

What: For approved UGC Blender furniture, place one collection instance in the room instead of translating or scaling its individual child meshes. Keep the original collection as non-root source data so it is not rendered twice.
Why: The accepted sofa geometry fingerprint includes component world matrices. An enclosing instance can change room placement while leaving child mesh, transform, UV/shader and packed-map fingerprints identical to the approved asset.
Use when: Assembling fixed assets into new room scenes. Verify both the unchanged local asset fingerprint and transformed world-space bounds; a matching local mesh alone does not prove correct placement or orientation.
Checks: Include the instance transform, room meshes/materials, lights and world state in the per-view snapshot; exclude only cameras. Independently reopen the saved room scene, check one instance and compare packed PNG bytes with approved map hashes.
Evidence: UGC/work/lesley-wallace-sofa-room-placement-2026-10-15/build_room.py, room_checks.py and verify.py passed for two camera views and the reopened scene. The sofa stays north-facing at x=.75-3.15, y=2.25-3.10 without changing its approved source .blend.
