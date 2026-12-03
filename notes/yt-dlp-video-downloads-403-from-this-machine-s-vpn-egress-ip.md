---
title: yt-dlp video downloads 403 from this machine's VPN egress IP; Firefox cookies are the only working bypass
tags: networking, tooling, vpn, youtube, yt-dlp
project: machine
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-08-18
---

What: `yt-dlp` metadata and extraction succeed, then the googlevideo download 403s:
`unable to download video data: HTTP Error 403: Forbidden`. The signed URL contains
`ip=2a0f:2746:...` — a VPN egress range (PIA). YouTube serves the API but blocks video
data from it.

Not fixable by the usual moves — all of these still 403'd:
  - `yt-dlp -U` (already on latest, 2026.07.04)
  - `--extractor-args "youtube:player_client=..."` with android_vr / tv / mweb / web_safari
    (`ios` returns "No video formats found")
  - legacy `-f 18`
  - `-4` (the signed URL still carried the IPv6 egress address)

Fix: `--cookies-from-browser firefox`. 539 KB fetched on the same clip that 403'd.

Browser choice is not free on this machine:
  - chrome / edge → "Could not copy Chrome cookie database" (locked while the browser runs)
  - brave → "Failed to decrypt with DPAPI"
  - **firefox → works**

Use when: any yt-dlp download here, not just Idea Lab. Subtitle-only fetches
(`--skip-download --write-auto-sub`) were never affected, which is why the transcript
lesson never hit this.

Evidence: `idea-lab/watch.py` defaults to `--cookies-from-browser firefox` and retries once
without cookies (covers VPN-off / no-Firefox).

## Update 2026-08-18 (claude-code)

SUPERSEDED 2026-08-18: cookies alone no longer work. Current working recipe below.

Symptom ladder on this machine (verified 2026-08-18 downloading archive footage for the
Going Concern channel):

  yt-dlp <id>                                  -> ERROR: HTTP Error 403: Forbidden
  yt-dlp --cookies-from-browser firefox <id>   -> ERROR: The page needs to be reloaded.
  + --extractor-args "youtube:player_client=mweb"          -> WORKS, but 360p only
  + --extractor-args "youtube:player_client=web_embedded"  -> WORKS, full DASH up to 1080p

So the fix is now cookies AND a player client override. Use web_embedded by default -
mweb only exposes progressive format 18 (640x360), which is useless for a 1080p timeline.

  yt-dlp --cookies-from-browser firefox \
         --extractor-args "youtube:player_client=web_embedded" \
         -f "bv*[height<=1080]+ba/b" -o "<name>.%(ext)s" <id>

Clients that do NOT work here: default web (403 on data fetch), web_safari and ios
("Only images are available"), tv and android_vr (no formats listed at all).

Verified end to end: 39s clip pulled at 1280x720 h264 + opus, merged to mkv, frame
extracted and visually confirmed as the correct footage. Always confirm with a frame
extract - a merged file that ffprobe reports as valid can still be the wrong video.

Player-client names and behaviour churn with yt-dlp releases (this was 2026.07.04). When
all of the above fails, re-run the ladder rather than assuming the network is at fault.
