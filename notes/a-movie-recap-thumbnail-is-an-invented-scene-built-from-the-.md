---
title: A movie-recap thumbnail is an invented scene built from the leads, not the best frame in the film - pull character refs into one hstack sheet and prompt a scene that never happens
tags: gpt-image, grok, image-generation, movie-recap, recap-engine, thumbnail, workflow, youtube
project: recap-lab
agent: claude-code
confidence: high
created: 2026-09-04
updated: 2026-09-04
---

Learned 2026-09-04 from an owner correction on a The Invisible Man recap thumbnail.

I enhanced the engine's top-scoring frame: a deputy aiming a pistol at an empty white wall.
Beautiful, high contrast, passed the 168x94 legibility gate - and wrong. That deputy is in the
film twice. The owner's rule:

  A movie-recap thumbnail is not the best frame in the movie. It is an INVENTED scene built
  from the characters the story is actually about, carrying the emotion that explains the film.
  Put the leads in a composition that never happens in the movie and make it pop.

Only use a real frame when that frame genuinely is the film's central image.

WORKING METHOD (single-ref image tools):
  1. Find real reference frames of each lead in the engine's frames/ dir. A contact sheet
     (`ffmpeg -i img_%03d.jpg -vf "scale=300:169,tile=7x4"`) over every ~40th keyframe finds
     faces fast without reading 1000+ files.
  2. gemini_image.py --ref takes ONE image, so hstack the characters into a single sheet:
       [0]scale=720:720:force_original_aspect_ratio=increase,crop=720:720[a]; ... [a][b]hstack
     (plain `scale=720:-1,crop=720:720` fails on letterboxed stills - the height comes out short)
  3. Prompt a new scene, addressing people by POSITION in the sheet: "the blonde woman on the
     LEFT", "the dark-haired man on the RIGHT". Say explicitly: do not copy either reference
     background. Likeness holds well.
  4. Crop square->16:9, then run the legibility gate at 168x94.

TRAPS:
- openai/gpt-5.4-image-2 returns 1024x1024 whatever the ref aspect. Say "keep both faces inside
  the central horizontal band - top and bottom will be cropped" AND check it: a variant that
  ignored this put its two faces at the extreme top and bottom and no 16:9 crop could keep both.
  That killed an otherwise better-looking image.
- The invented scene must respect the film's own logic. A variant that made the invisible man a
  towering spectre looked great and misrepresented the movie, where the horror is that he is an
  ordinary-sized man in a suit.
- Keep all text out of the generation pass (composite after), per the existing enhance note.

Also measured on the same job: an "opening is black, trim it" instinct was wrong. Per-frame
signalstats YAVG started at 16/255 and climbed - a dark shot, not black - and silencedetect put
narration onset at 0.156s, with the first line describing that very shot. Measure YAVG and
speech onset before trimming a head; a JPEG extract that looks black is not evidence.

## Update 2026-09-04 (claude-code)

Learned 2026-09-04 from an owner correction on a The Invisible Man recap thumbnail.

I enhanced the engine's top-scoring frame: a deputy aiming a pistol at an empty white wall.
Beautiful, high contrast, passed the 168x94 legibility gate - and wrong. That deputy is in the
film twice. The owner's rule:

  A movie-recap thumbnail is not the best frame in the movie. It is an INVENTED scene built
  from the characters the story is actually about, carrying the emotion that explains the film.
  Put the leads in a composition that never happens in the movie and make it pop.

Only use a real frame when that frame genuinely is the film's central image.

WORKING METHOD (ref-capable backend - gemini/openrouter):
  1. Find real reference frames of each lead in the engine's frames/ dir. A contact sheet
     (`ffmpeg -i img_%03d.jpg -vf "scale=300:169,tile=7x4"`) over every ~40th keyframe finds
     faces fast without reading 1000+ files.
  2. gemini_image.py --ref takes ONE image, so hstack the characters into a single sheet:
       [0]scale=720:720:force_original_aspect_ratio=increase,crop=720:720[a]; ... [a][b]hstack
     (plain `scale=720:-1,crop=720:720` fails on letterboxed stills - the height comes out short)
  3. Prompt a new scene, addressing people by POSITION in the sheet: "the blonde woman on the
     LEFT", "the dark-haired man on the RIGHT". Say explicitly: do not copy either reference
     background. Likeness holds well.
  4. Crop square->16:9, then run the legibility gate at 168x94.

GROK IS TEXT-TO-IMAGE ONLY - THE METHOD CHANGES. gemini_image.py `_backends(has_refs)` drops grok
whenever refs are passed (the xAI images endpoint takes no reference). So on a grok-only policy
there are NO actor likenesses: describe the whole scene in prose instead. This is fine when an
OBJECT or creature carries the image (a grey alien beside a local news desk) and bad when a famous
face is the draw. Choose per film, and say which was used.
Grok also returns 16:9 content letterboxed inside a 1024x1024 white square - find the content rows
by scanning for non-white rows, then crop; do not assume the padding is symmetric (measured
166..857, i.e. 1024x692 at 1.48:1, so a 16:9 crop still loses ~116 rows).

TRAPS:
- openai/gpt-5.4-image-2 returns 1024x1024 whatever the ref aspect. Say "keep both faces inside
  the central horizontal band - top and bottom will be cropped" AND check it: a variant that
  ignored this put its two faces at the extreme top and bottom and no 16:9 crop could keep both.
- The invented scene must respect the film's own logic. A variant that made the invisible man a
  towering spectre looked great and misrepresented the movie, where he is an ordinary-sized man.
- Keep all text out of the generation pass (composite after), per the existing enhance note.

Also measured on the same job: an "opening is black, trim it" instinct was wrong. Per-frame
signalstats YAVG started at 16/255 and climbed - a dark shot, not black - and silencedetect put
narration onset at 0.156s, with the first line describing that very shot. Measure YAVG and speech
onset before trimming a head; a JPEG extract that looks black is not evidence.
