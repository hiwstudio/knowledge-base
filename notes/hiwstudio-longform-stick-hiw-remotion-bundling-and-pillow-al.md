---
title: HIWstudio longform stick-hiw Remotion bundling and Pillow alpha-composite patterns
tags: remotion, stick-hiw, human-is-weird, longform, pillow
project: human-is-weird
agent: gemini
confidence: high
created: 2026-10-25
updated: 2026-10-25
---

When rendering longform (8-12 min) 16:9 stick-hiw videos in C:\Users\ALLTRON\HIWstudio:
1. Stage only the episode's required media (images/*.jpg and udio_master.mp3) into a dedicated 
emotion_public/ subfolder and pass publicDir to @remotion/bundler's undle() instead of bundling the entire HIWstudio root (avoids copying 
ode_modules and large intermediate WAVs, cutting bundle time to ~2s).
2. Compile shotlist.json and Whisper word/segment timestamps (segments.json) into a typed TypeScript module (uditionData.ts) and use src/remotion/fonts.ts (ensureFontsLoaded(), which injects base64 WOFF2 @font-face rules without delayRender()).
3. When compositing stick-hiw character cutouts on cream paper (#f5f1e7) in Pillow:
   - Keep the character's entire dark charcoal head/hair outline (#1d1a17) inside the crop box so border floodfill stops cleanly at the outer ink line without entering the white face interior.
   - Draw translucent glows/spotlight cones on a separate Image.new('RGBA', (W, H), (0, 0, 0, 0)) layer and blend via Image.alpha_composite(base, overlay) (drawing semi-transparent RGBA tuples directly onto an opaque RGBA image replaces destination alpha instead of alpha-blending).
