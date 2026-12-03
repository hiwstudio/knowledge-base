---
title: Male creator profiles require gender-aware scene resolution and direct reference conditioning for facial hair and locs consistency
tags: ugc, identity, character-sheet, generation, gender
project: UGC
agent: gemini
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

When creating male creator profiles in Digital Identity OS:
1. scenes.py and backends.py require gender-aware prompt and derivation handling (man/woman, he/she, his/her, _SAME_MAN clause) rather than hardcoded female pronouns.
2. Character sheets for subjects with distinct locs, facial hair, and unilateral earrings (e.g. left hoop) maintain superior anatomical and structural consistency when each view is directly conditioned on the canonical face master.
3. The uncropped full-body studio view (full-body-front) can immediately lock the signature studio wardrobe entity using identity.py request <pid> <outfit_slug> --purpose master --from <full_body_asset_id>.
