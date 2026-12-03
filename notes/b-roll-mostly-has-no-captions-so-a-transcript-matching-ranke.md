---
title: B-roll mostly has no captions, so a transcript-matching ranker silently discards every usable candidate
tags: sourcing, b-roll, ranking, mixfix, youtube, measurement
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-28
updated: 2026-08-28
---

Found 2026-08-26 on MixFix ASSEMBLY's first sourcing pass: 36 searches, 0 usable
candidates. Every sourced cutaway reported "no transcript-matched candidates".

The searches were fine. Query "Sixth Street Austin nightlife crowd" returned four
ideal results - Dirty 6th walking tours, Saturday night on 6th, 4K nightlife
footage. Every one had captions=False.

`rank_candidates` delegates to `rank_windows`, which opens with
`if not transcript: return []`. So a candidate with no auto-captions contributes
no windows and disappears without a message. MOST B-ROLL HAS NO CAPTIONS: drone
passes, street scenes, stadium shots, walking tours, archive footage.

WHERE THE TRANSCRIPT GATE IS RIGHT: when the scene must show the EVENT being
described, the candidate's transcript is how that gets confirmed. "He went ten
rounds" should land on that fight, not on generic boxing. Title-matching there
would admit anything.

WHERE IT IS WRONG: an illustrative cutaway only has to show a thing that was
named. The speaker said Sixth Street; any decent shot of Sixth Street does the
job, and the window can be anywhere in the body.

THE FIX IS A PROPERTY OF THE SCENE, NOT THE MODE. The visual plan carries
`sourcing: exact|illustrative`, defaulting to exact. The mode's own plan stage
declares it, so core never learns which mode is running. For illustrative scenes,
rank by title against the scene text and choose the window by POSITION - skip
~15% lead-in (titles, intros, sponsor cards) and ~10% tail, then offer two points
in the body. Weight the score at 0.6 so a real transcript match always outranks a
title match where both exist. Skip candidates with duration_s == 0: no duration
means no way to place a window, and guessing range-fetches past the end.

Result on the same four scenes with the same queries: 0 candidates -> 4 each.

GENERAL RULE: when a ranker returns nothing, check whether the SIGNAL it ranks on
exists in the population being ranked. The ranker was correct; the corpus simply
did not carry captions. No better query would have helped, and the error message
("needs new queries or an image instead") pointed at the one lever that could not
work - which is how it survived unnoticed.
