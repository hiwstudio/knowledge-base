---
title: UGC furniture continuity needs a geometric silhouette check beyond reference hashes
tags: blender, camera, continuity, geometry, orientation, quality, sofa, ugc
project: UGC
agent: codex
confidence: high
created: 2026-10-15
updated: 2026-10-18
---

What: Lesley's approved sofa reference has a structural back/arm step that is less faithfully apparent in the first room render and initial second view than in the revised check. Perspective affects screen-space heights, so this is a visual mismatch/failed proof, not a numerical height measurement.
Why: The pipeline stores reference images and prompts, not a fixed sofa mesh. Its verify.py checks input hashes, packaging, request refs and statuses; those can all pass while the generator redraws a different back/arm profile. Sofa text gives overall height/seat height but not separate structural-back and arm heights.
Use when: Reviewing future room consistency. Check structural silhouette/junctions separately from color, cushion count and source integrity. Do not certify shape continuity merely because the latest image looks closer or the references are lossless.
Proposed next test, not yet implemented: fit one fixed 3D sofa to the approved source, approve front/side/rear renders, then reuse geometry/materials with saved cameras and original artwork textures. Fixed 2D room plates plus protected foreground compositing are an interim option limited to those viewpoints. Blender 3.4.1 --background --version works locally; renderer/model quality is not tested.
Evidence: UGC/work/lesley-wallace-living-assembly-2026-10-15/SOFA-CONTINUITY-AUDIT.md and GEOMETRY-LOCK-PROPOSAL.md; no canonical/profile/request changes made during diagnosis.

## Update 2026-10-15 (codex)

What: A local Blender 3.4.1 / Cycles CPU proof can keep a UGC sofa's geometry and materials fixed while cameras change; save one .blend, fingerprint mesh vertices/faces/transforms and material nodes before and after each render, then independently reopen the saved scene.
Why: This checks actual scene geometry rather than only the input-reference hashes. Separate arm, structural-back and cushion-top heights; proposed dimensions from a 2D reference still need owner silhouette approval.
Gotcha: Full-width back panels and full-depth arms can overlap on coplanar outside faces and produce a false black strip in Cycles. Terminate the arms at the panel front and assert the join; Auto Smooth must be enabled before applying Blender 3.4 weighted normals.
Use when: Testing furniture continuity across room cameras. Keep the pilot outside canonical assets until selected, and do not generatively repaint the whole protected scene afterward.
Evidence: UGC/work/lesley-wallace-sofa-geometry-proof-2026-10-15/build_sofa.py, verify_saved_scene.py and camera renders; reopened .blend mesh signature and bounds passed. This proves continuity of the stored model, not exact reproduction of an AI reference or user approval.

## Update 2026-10-18 (codex)

What: In this project's Blender X-east/Y-south/Z-up convention, a camera on +Y facing -Y reads screen-left toward +X. A south-facing sewing machine must place its needle at +X and controls/handwheel at -X to match the approved frontal reference.
Why: World-axis labels alone do not establish screen-left/right; the camera basis determines it. Valid source hashes and correct room footprints can still hide a reversed functional object.
Use when: Reconstructing asymmetric tools or furniture. Check the rendered operating-front silhouette and component order, then correct only the newly authored geometry; never mirror approved source images or a whole room as a shortcut.
Evidence: UGC/work/lesley-wallace-studio-native-v1-2026-10-18/build.py, verify.py and the corrected sewing-detail.png. Reopened native geometry and image review passed.
