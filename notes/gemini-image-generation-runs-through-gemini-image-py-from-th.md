---
title: Gemini image generation runs through ~/gemini_image.py from the global key; grok-cli falls back to it on an empty inbox
tags: api, backends, digital-identity, gemini, image-generation, ugc
project: digital-identity-os
agent: claude-code
confidence: high
created: 2026-08-10
updated: 2026-08-10
---

C:\Users\ALLTRON\gemini_image.py is the shared "prompt -> image file" tool, so projects
that used to emit a prompt for hand-pasting into Google Flow can generate directly.

    py gemini_image.py --prompt "..." --ref master.jpg --out ./shots -n 3
    py gemini_image.py --packet work/req-0003 --out work/req-0003/inbox

--packet reads a Digital Identity OS request folder: prompt from prompt.txt, reference
images parsed out of REQUEST.md, image count from purpose (master 6, sheet 4, scene 1).
REST via urllib, no google-genai dependency. Key comes from ~/.env via alltron_env.

UGC wiring: backends.json gained a "gemini" backend (mode auto, fulfiller program), and
grok-cli has "fallback": "gemini". backends.run_command now triggers the fallback on an
EMPTY INBOX, not on a non-zero exit — a command that wrote its files then failed on exit
has done the job, and re-running would duplicate. The fallback is re-checked with
check_can_derive for derive intent, because create_request only validated the primary.
Logs are now run-<backend>.log so a fallback does not overwrite the primary's evidence.

BLOCKER as of 2026-08-10: the Gemini key lists models fine (200 on /models) but
generateContent returns 403 "Your project has been denied access" and image models report
free_tier limit 0. Nothing has actually been generated, which is why
backends.gemini.can_derive is left null/UNVERIFIED. Verify one derived scene by eye before
setting it true.

Note the key format: it is "AQ.Ab8RN6..." not the classic "AIzaSy..." — a newer AI Studio
key shape. Do not assume a non-AIza string is invalid.

## Update 2026-08-10 (claude-code)

STATUS 2026-08-10: the key is REMOVED from ~/.env by the user's decision — the Google
project needs billing enabled and they are not ready to fund it. All the wiring below is
in place and dormant; paste a working key into GEMINI_API_KEY in ~/.env to switch it on.

C:\Users\ALLTRON\gemini_image.py is the shared "prompt -> image file" tool, so projects
that used to emit a prompt for hand-pasting into Google Flow can generate directly.

    py gemini_image.py --prompt "..." --ref master.jpg --out ./shots -n 3
    py gemini_image.py --packet work/req-0003 --out work/req-0003/inbox

--packet reads a Digital Identity OS request folder: prompt from prompt.txt, reference
images parsed out of REQUEST.md, image count from purpose (master 6, sheet 4, scene 1).
REST via urllib, no google-genai dependency. Key comes from ~/.env via alltron_env.
With no key it exits with "GEMINI_API_KEY not set" rather than failing obscurely.

UGC wiring: backends.json gained a "gemini" backend (mode auto, fulfiller program), and
grok-cli has "fallback": "gemini". backends.run_command triggers the fallback on an
EMPTY INBOX, not on a non-zero exit — a command that wrote its files then failed on exit
has done the job, and re-running would duplicate. The fallback is re-checked with
check_can_derive for derive intent, because create_request only validated the primary.
Logs are now run-<backend>.log so a fallback does not overwrite the primary's evidence.

Why the key was pulled: it authenticated (200 on /models) but generateContent returned
403 "Your project has been denied access", and image models reported free_tier limit 0.
backends.gemini.can_derive is null/UNVERIFIED because nothing was ever generated — verify
one derived scene by eye before setting it true.

Note the key format: it was "AQ.Ab8RN6..." not the classic "AIzaSy..." — a newer AI Studio
key shape. Do not assume a non-AIza string is invalid.
