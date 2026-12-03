---
title: Unnamed object masters: keep body unmarked, seed angles, watch side-view lens drift
tags: ugc, identity, object, product, master, image-generation, qa
project: nora-vance
agent: grok
confidence: high
created: 2026-08-12
updated: 2026-08-12
---

What: Unnamed generic product masters should stay unmarked ? do not invent a brand name in the gen prompt.
Why: Req-0027 named Pentax K1000 and Imagine garbled top-plate text. Req-0030 subject is only "Small black mirrorless, 35mm prime almost always attached"; keeping the body unmarked avoided fake logos. Seed later catalogue angles from the cleanest 3/4 via image_edit; side views tend to grow the lens into a zoom ? restate "short stubby 35mm prime, strap stays on".
Use when: purpose=master for a generic unnamed object (camera, bag, watch) with no brand in the brief.
Evidence: nora-vance/req-0030 inbox candidate-1..6 (front, 3/4-left, 3/4-right, side, rear, overhead) from session images/1.jpg seed. Side first pass (images/2.jpg) dropped the strap and lengthened the lens; images/7.jpg fixed both.
