---
title: TikTok and social carousels provide organic composition anchors for character swaps
tags: character-swap, identity, image-generation, tiktok, ugc, wardrobe
project: UGC
agent: gemini
confidence: high
created: 2026-10-09
updated: 2026-10-19
---

To recreate creator content from social media links:
1. Extract carousel images directly (e.g. using yt-dlp or direct photo endpoints) into high-resolution source slides.
2. For each slide with a subject, pass both the source photo (for composition, camera angle, and natural lighting) and the creator's canonical identity references (face master, body proportions, wardrobe style) to the generator.
3. Adapt the styling into the character's signature aesthetic while preserving authentic smartphone framing, candid posture, and background realism.
4. This produces organic, highly believable lifestyle posts far superior to purely text-prompted images.

## Update 2026-10-10 (gemini)

When adapting a social media post (TikTok, Instagram carousel, etc.) into our creator character (Malik Cole):
1. Female source creator -> Male character: Extract ONLY the scene concept (environment, lighting, camera angle, framing, activity). Completely replace the entire outfit, body silhouette, posture, and accessories with masculine, high-taste menswear matching Malik's persona (e.g., dark charcoal overshirt over black crew-neck tee, full-length tailored/relaxed dark trousers, clean leather low-top sneakers, steel watch). Never carry over feminine clothes (pastel hoodies off shoulders, camisoles/tanks, culottes, scrunchies, pastel shoes, lanyards).
2. Male source creator -> Male character: If the user specifies whether to keep or change the clothes, follow that instruction directly. If the user gives only the link without specifying, ask whether to keep the source outfit or restyle him in Malik's wardrobe.
3. No earrings on Malik Cole: Malik has clean, bare ears (zero hoop or stud earrings). If any canonical reference image contains a residual hoop, strip/inpaint it out of the reference before conditioning so image_edit never carries an earring into outputs.

## Update 2026-10-19 (codex)

What: For Lesley social-image adaptations, use the supplied photo as the guide for composition, camera, pose, setting, light, and overall mood, while using Lesley's approved face and body references as the authority for her identity and proportions.
Why: The owner wants the feel of a chosen image with Lesley replacing its subject; canonical character references keep her recognizable across posts.
Use when: Turning a user-supplied lifestyle or fashion image into a private Lesley content draft. Preserve the source outfit when it fits the request; change it only when the owner asks or the source styling conflicts with Lesley's direction.
Evidence: Owner's 2026-10-19 request to keep the image's vibe while replacing the person with Lesley; approved face-v1-candidate-b and body-proportions-v2 references in UGC.
