---
title: A sourced cutaway that exhausts its retry loop after a manual archive fetch lands must be spliced into timeline.json by hand - the engine won't retry an exhausted scene
tags: mixfix, assembly, throttling, timeline, manual-splice, throughcut
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-31
updated: 2026-08-31
---

Found 2026-09-01 on the Throughcut/lex-lincoln-497 assembly run, extending the known throttling
workaround (manual yt-dlp fetch with a clean rate budget, seeded into archives/ under the exact
filename fetch_segment/_covering_segment expects).

That trick works cleanly for the MAIN window (assembly_extract) because nothing has raced ahead
of it. It does NOT work for a per-scene sourced cutaway (research_extract's select_clip/verify_clip
loop) if the engine already exhausted that scene's candidate shortlist (status="exhausted",
candidate_idx past the list length) before the manual archive file existed — the resume path just
reports "no usable candidates downloaded" without re-attempting extract_section, because the
per-candidate loop that would call fetch_segment never runs again once a scene is exhausted.

FIX: cut the exact scene-duration clip locally from the manually-fetched archive with
mixfix.research.cut_section (offset = candidate's clip_start_ms - archive's padded start), write
it to library/clips/<sha1>.mp4 (any deterministic hash works — assemble.py reads visual["path"]
directly, never re-derives it from asset_id), then patch projects/<proj>/timeline/timeline.json's
scene["visual"] dict to the same shape the engine writes on a real accept (asset_id, path, kind,
confidence, trim_in_ms=0, trim_out_ms=<scene duration_ms>, source{title,channel,url,clip_start_ms,
clip_end_ms,manual:true}). The review board (mixfix/preview.py) correctly reads `source.manual`
and shows "hand-picked" — verified this before approving, rather than trusting the patch blind.

Only do this for a scene you've already reviewed and approved a specific candidate for (storyboard
frames checked) — this is executing an already-made editorial decision that the network kept
failing, not skipping the judgment step itself.
