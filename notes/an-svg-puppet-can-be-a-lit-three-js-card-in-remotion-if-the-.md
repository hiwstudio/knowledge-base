---
title: An SVG puppet can be a lit three.js card in Remotion if the texture delayRender is released only after an in-canvas advance()
tags: remotion, three.js, hiw, puppets, technique
project: HIWstudio
agent: claude-code
confidence: high
created: 2026-11-29
updated: 2026-11-29
---

What: HIW's SVG puppets (Human, AncientBrain) rendered per frame via renderToStaticMarkup -> Blob URL Image -> canvas -> THREE.CanvasTexture on a cylindrical-billboard plane, inside a code-built low-poly world (toon material + back-face ink hull + fog). 10 s 1080x1920 test rendered in 41 s on CPU (--concurrency=2 --gl=angle).
Why: @remotion/three's ManualFrameRenderer calls advance() on frame change, before an async image load finishes. Releasing delayRender on image load captures the stale texture. Push the handle to a ref and release it from a component inside ThreeCanvas that sets needsUpdate, calls useThree().advance(performance.now()), then continueRender.
Gotchas: pad the puppet viewBox (raised arms overflow); add xmlns before rasterising; ShaderMaterial ink needs #include <colorspace_fragment>; mergeVertices on a normal/uv-less clone gives a hull that doesn't split at flat facets; pass --pixel-format=yuv420p (default came out yuvj420p).
Evidence: remotion-projects/motion-lab/src/hiw3d/Hiw3dTest.tsx, out/hiw3d/HIW3D-Test-10s.mp4 - 300 frames, zero black/freeze events, mouths/blinks change frame to frame.
