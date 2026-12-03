---
title: FlowDeck must match asset-picker rows by exact file name, because substring matching picks the wrong reference when one name contains another
tags: flowdeck, google-flow, reference-images, asset-picker, debugging
project: HIWstudio
agent: claude-code
confidence: high
created: 2026-11-24
updated: 2026-11-24
---

What: An image job with references mo.jpg and style-vivid-mo.jpg timed out "waiting for <name> in the asset picker". optionNamed used textContent.includes(name), so "mo.jpg" matched the style-vivid-mo.jpg row first. That row disappeared once attached, and the real second reference was never found.
Fix (image 0.4.8 / video 1.1.0): read the row's first leaf <span> (live row = <span>file name</span><span>Image</span>), compare it exactly, and allow a trailing-ellipsis prefix for truncated names. Verified on the live picker 2026-11-24.
Use when: writing FlowDeck jobs. Still give references product-prefixed names where no name contains another (e.g. jolt01-mo-character.jpg, jolt01-style-vivid.jpg).
