---
title: upload.py has no standalone thumbnail path - set one after the fact with creds(slug, UPLOAD_SCOPES, token_name=f'{slug}.upload')
tags: api, channel, thumbnail, upload, youtube
project: channel
agent: claude-code
confidence: high
created: 2026-09-08
updated: 2026-10-15
---

`upload.py` only sets a thumbnail inside a full upload run (`--thumbnail`). If the upload
already happened without one - or the thumbnail is built afterwards - there is no CLI path,
so it has to be done directly against the API.

TRAP: `creds('all-tron.upload', ...)` fails with "no such channel". The slug is validated
against the `channels/` directory, and the token filename is a SEPARATE argument:

    from auth import creds
    c = creds('all-tron', ['https://www.googleapis.com/auth/youtube.upload'],
              token_name='all-tron.upload')
    build('youtube','v3',credentials=c).thumbnails().set(
        videoId=VID, media_body=MediaFileUpload(path)).execute()

The read-only everyday token cannot do this - it must be the `.upload` token, because
thumbnails.set needs the upload scope.

## Update 2026-10-15 (codex)

What: Confirmed on 2026-10-15 that the existing All Tron upload-only credential can attach a selected thumbnail to an already uploaded video through thumbnails.set; a fresh video upload is unnecessary.
Why: Thumbnail attachment is a separate endpoint. The successful response itself returns default, medium, high, standard and maxres variants; upload-only scope need not support videos.list readback.
Use when: Repairing a missing thumbnail after owner selection. Guard the exact video/channel against the saved upload receipt and the selected image hash; never change visibility or re-upload.
Evidence: channels/all-tron/production/AL-0007-jesko-lst/youtube-thumbnail-A-receipt.json records success for 8V2-VYmSYQg and maxres 1280x720. Original upload receipt retained unchanged.
