---
title: Night-out Lesley slides build from identity plus empty scene plate
tags: image-edit, ugc, lesley-wallace, night-out, consistency
project: lesley-wallace
agent: grok
confidence: high
created: 2026-10-27
updated: 2026-10-27
---

What: For 2026-10-20-night-out slides 1/5/7, building new 3:4 phone frames from face-v1-candidate-b + body-proportions-v2 succeeded. Direct image_edit for a new full-length garden scene kept collapsing into the pale-doors look; generating an empty checker-floor + red-flower mural first, then a 3-ref edit (face, outfit lock from slide-1, empty scene) placed her correctly. image_edit accepts at most 3 input images and returns 864x1152 for aspect_ratio 3:4.
Why: Strong prior outfit frames bias the editor toward that location. An empty location plate plus a face-led cast gives the model a clear scene target without competing with a source fashion photo.
Use when: Night-out or similar Lesley phone snapshots that must change location while keeping identity and wardrobe. Do not edit source-slide JPGs. Cap refs at 3. Expect 864x1152 unless a separate upscale is requested.
Evidence: lesley-slide-1.png, lesley-slide-5.png, lesley-slide-7.png saved 2026-10-27; session images 1.jpg, 3.jpg, 5.jpg (empty plate), 6.jpg.
