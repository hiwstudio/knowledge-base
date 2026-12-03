---
title: Lesley room continuity should use individual artwork and selected anchor-object masters
tags: artwork, assets, blender, continuity, reflection, ugc, user-preference
project: UGC
agent: codex
confidence: high
created: 2026-10-15
updated: 2026-10-17
---

What: The owner wants recurring wall artwork generated and approved individually, with selected larger living-room anchors also established separately, before assembling Lesley's furnished room.
Why: Two room drafts changed the art and furnishings; a recognizable set of reusable object masters plus fixed placement gives each later shot explicit continuity targets. Do not attempt to master every minor prop.
Use when: Lesley home/room generation. Propose three artwork masters, sofa, coffee table and cabinet plus the already planned oval mirror; use approved room/shell/plan references and attach the visible object IDs to every scene. Existing scenes.py resolve reads only spec.objects and does not automatically add room inventory.
Caveat: Reference conditioning is not an exact pixel guarantee. Check each render; reuse source artwork through compositing when exact motifs are essential. Neither of the two current living-room drafts was selected by this discussion.
Evidence: Owner's asset-first continuity proposal in this chat; UGC/work/lesley-wallace-room-review-2026-10-14/ASSET-FIRST-PROPOSAL.md; scenes.py lines 86-91 and 113-126.

## Update 2026-10-15 (codex)

Update: The owner selected the artwork set from the latest corrected living room. Approval is scoped to those three wall designs; it does not approve the furnished room, furniture or newly generated frontal reconstructions.
Implementation pattern: preserve the selected room image unchanged as a scoped art-collection source plate, with its original generation provenance. Separate artwork-master requests then derive directly from this owner-selected canonical source. The contextual room pixels are not a home-living master and the collection reference is not another object to hang.
Evidence: UGC/work/lesley-wallace-art-review-2026-10-15/manifest.json and REVIEW.md; source req-0012, frontal candidate requests req-0013 through req-0015. The small angled source still caused motif and linework reinterpretation, especially in the lower piece, so those outputs remain candidates rather than being silently locked as exact copies.

## Update 2026-10-15 (codex)

Update: Once the owner approves reconstructed standalone artwork views, those exact frontal files become the visual authority for future scenes, not the smaller historical room-source pixels. A source collection is provenance and a scoped selection aid, not a competing design reference forever.
Use when: Object-first room assembly after candidate approval. Register each accepted object through ingest, keep the source and rejected alternates intact, and resolve future shots to accepted object IDs. Otherwise the original room and accepted frontal reconstruction can pull later generations toward two incompatible designs.
Evidence: UGC/work/lesley-wallace-art-review-2026-10-15/manifest.json records the approval and canonical paths; profiles/lesley-wallace object notes explicitly identify frontal master precedence. Artwork 03 differences were disclosed before its approval. Furniture candidates are independent fresh designs, not an assumption that art-only source approval also approved its sofa or cabinet.

## Update 2026-10-16 (codex)

What: Keep canonical framed artwork as packed original PNGs on upright UV-cropped planes, with native backing geometry; do not repaint motifs while assembling Lesley's room.
Why: A scene can preserve source-byte identity while letting perspective and lighting change displayed RGB; a real mirror will legitimately show the design reversed.
Use when: Building alternate views of a fixed native room from approved individual art masters.
Checks: Pin packed-image SHA256, crop UVs, face normals and upright corner order; verify the mirror shader has reflectivity and no catalog-reflection texture.
Caveat: Photo-based frame fronts retain baked highlights and are not full 3D scans. Furniture modeled from 2D references still needs its own review.
Evidence: UGC/work/lesley-wallace-living-furnished-v1-2026-10-16/verify.py passed independently reopened Blender checks, and both final camera views were visually checked.

## Update 2026-10-17 (codex)

Update: On 2026-10-17 the owner explicitly requested replacing the oval mirror above Lesley's living-room cabinet with an antique-style art piece, to avoid reflection continuity concerns in future images.
Use when: Future Lesley room assembly; prefer a fixed non-reflecting artwork in that position, not the old mirror or its reflected opposite wall.
Implementation: New landscape painting is a separate packed image source on diffuse matte canvas, with an aged-gold native frame and no glass. It remains a design candidate until owner approval; placement center retained above the cabinet.
Preserve: Keep the historical mirror master and prior native scenes; removing the mirror from a new draft does not authorize deleting canonical history.
Evidence: Owner request in this chat; UGC/work/lesley-wallace-antique-art-v2-2026-10-17/REVIEW.md.
