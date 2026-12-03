---
title: MixFix assembly rejects visual_type image at the schema - it validated then rendered nothing and silently cost a video 5 of 13 cutaways
tags: mixfix, assembly, schema, bugfix, cutaways, silent-failure
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-31
updated: 2026-08-31
---

Found the hard way 2026-08-31 on JRE #2546, having ALREADY written the warning down.

WHAT HAPPENED: planned 13 cutaways, 5 as visual_type "image". They passed validation,
appeared in the plan, and rendered NOTHING. The exported manifest carried 7 visuals, not
13, and coverage sat at 52.5%. QA passed the whole time — a missing cutaway is not a
render defect, so nothing downstream complains.

WHY: "image" is MIX's legacy single-still type. mixfix/pipeline.py only handles it in the
MIX visual_plan path ("legacy single-still"); assembly's generate_visuals builds montages
ONLY for visual_type == "generate". So an image cutaway is valid, planned, and inert.

THE FIX (schema, not documentation): validate_insert_plan now rejects "image" outright —
`visual_type must be video or generate` plus a message saying image is legacy and that a
one-shot still is a "generate" with a SINGLE segment. The prompt's type list and return
contract dropped it too. Test: test_image_visual_type_is_rejected_because_it_renders_nothing.
Four older tests had encoded the wrong contract and were updated. 221 tests green.

RESULT ON THE VIDEO: converting the 5 to single-segment generate took coverage
52.5% -> 85.7%, max gap 19.4s -> 13.1s, 12 visuals in the final cut (the 13th was a
deliberate reject with no usable footage).

THE LESSON THAT COST THE MOST: I had documented this exact trap in an earlier note
("planning a cutaway as image silently produces nothing") and then did it anyway. A
warning in a KB note does not prevent the mistake; a schema rule does. When a failure mode
is silent AND known, encode it as a validator the same session you discover it — otherwise
the note is just a record of a bug you will hit again.
