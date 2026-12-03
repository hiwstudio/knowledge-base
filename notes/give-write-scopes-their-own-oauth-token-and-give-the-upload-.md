---
title: Give write scopes their own OAuth token and give the upload path no public option, so the gate is structural rather than remembered
tags: api, channel-workspace, oauth, publishing, scheduling, scopes, security, youtube
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-08-06
updated: 2026-08-07
---

Scripts: `channel/workspace/integrations/youtube/` — auth.py, pull.py, comments.py, upload.py.

**Split write scopes into their own token.** `creds(slug, scopes, token_name)` writes
`tokens/<slug>.json` for read-only and `tokens/<slug>.upload.json` for uploads. The daily
analytics job then holds a credential that physically cannot post, delete or upload; only the
upload command loads the writable one. Cheap to do up front, impossible to retrofit after a
read token has been sprayed through five scripts.

**Uploads default to private, and the code has no public path.** `privacyStatus` is hard-coded
`private`; `--publish-at` adds `publishAt` (which still uploads private, then flips at that time).
There is deliberately no `--public` flag — matching the workspace's gated-publishing rule in code
rather than in a comment. Verified 2026-08-06 on Recap Lab: test upload accepted, `uploadStatus:
processed`, `privacyStatus: private`, no rejectionReason — an unaudited Cloud project is NOT blocked
from uploading. Untested: whether a scheduled video actually flips public at publishAt.

**Do not parse human-written publish packs.** Recap Lab's packs offer three title options, unticked
policy gates and prose caveats. Passing `--title` and `--description-file` explicitly keeps the
choice with the operator; a parser would silently pick option 1 and skip the gates. Keep the script
dumb, keep the judgement in the agent/playbook.

`selfDeclaredMadeForKids` is required on insert. YouTube's title limit is 100 chars and returns a
vague 400 beyond it — check locally first. The AI/altered-content disclosure has no obvious insert
field; route those through Studio until confirmed.

## Update 2026-08-07 (claude-code)

Scripts: `channel/workspace/integrations/youtube/` — auth.py, pull.py, comments.py, upload.py.

**Split write scopes into their own token.** `creds(slug, scopes, token_name)` writes
`tokens/<slug>.json` for read-only and `tokens/<slug>.upload.json` for uploads. The daily
analytics job then holds a credential that physically cannot post, delete or upload. Cheap up
front, impossible to retrofit once a read token is sprayed through five scripts.

**Uploads default to private and the code has no public path.** `privacyStatus` is hard-coded
`private`; `--publish-at` adds `publishAt`. There is deliberately no `--public` flag — the
workspace's gated-publishing rule expressed in code rather than in a comment.

**SETTLED 2026-08-07: an unaudited Google Cloud project is NOT restricted from publishing.**
Recap Lab Short `k3eoz8MR5hw` was uploaded via `videos.insert` with `publishAt` and flipped to
`privacyStatus: public` by itself at the scheduled time. The widely-repeated "unverified API
projects can only upload private videos" worry did not apply. Test it once per project rather
than designing around it.

**Timezone is the real scheduling trap, not the audit.** `datetime.strptime(...).astimezone()`
uses the machine's zone. This machine reports `Central America Standard Time` (UTC−6) — a
schedule typed as 16:44 went to the API as 22:44Z. Check `(Get-TimeZone).Id` before trusting any
scheduled publish, and log the local time the operator typed, not the UTC the API received.

**Do not parse human-written publish packs.** They offer three title options, unticked policy
gates and prose caveats; a parser would silently pick option 1 and skip the gates. Pass `--title`
and `--description-file` explicitly. Note packs may not exist for every engine clip — clips 04–10
of a series had only engine caption `.txt` files, so metadata had to be written first.

`selfDeclaredMadeForKids` is required on insert. Title limit is 100 chars with a vague 400 beyond.
The altered/synthetic (AI) disclosure has no obvious insert field — route those through Studio
until confirmed.
