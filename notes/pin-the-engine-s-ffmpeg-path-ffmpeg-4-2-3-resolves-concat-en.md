---
title: Pin the engine's ffmpeg: PATH ffmpeg 4.2.3 resolves concat entries against the CWD while a current build resolves them against the concat file
tags: ffmpeg, windows, concat, render, bugfix, mixfix, measurement
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-19
updated: 2026-08-19
---

Measured 2026-08-19 while stabilising MixFix.

The first `ffmpeg` on PATH on this machine is ImageMagick's bundled build:
version 4.2.3, from 2020. It is NOT equivalent to a current ffmpeg.

Concrete divergence that broke renders — a concat list whose entries are
relative to the concat file's own directory, invoked with an absolute path to
that concat file while the process cwd is elsewhere:

    ffmpeg 4.2.3  -> "Impossible to open 'split_segments/000_x.mp4'"
                     (resolves entries against the WORKING DIRECTORY)
    ffmpeg 8.1.2  -> exit 0
                     (resolves entries against the CONCAT FILE's directory)

Renders therefore passed or failed depending on the process's cwd, which never
appears in the traceback. It presents as an intermittent "Impossible to open"
and sends you hunting for a path bug in your own code that is not there.

Fix: resolve the binary explicitly, never call bare "ffmpeg"/"ffprobe":
    FFMPEG_BIN / FFPROBE_BIN env -> WinGet Gyan.FFmpeg build -> shutil.which
(mixfix/tools.py; the same pattern already exists in clipinn/utils.py and VCE).
A test scans the packages for `["ffmpeg"` / `["ffprobe"` so a new call site
cannot silently reintroduce the 2020 build for one invocation.

Related trap found in the same pass: `subprocess.run(..., check=True,
capture_output=True)` for ffmpeg raises CalledProcessError whose str() is only
the command and an exit code — the real reason sits in .stderr where no
traceback prints it, so every render failure looks identical and tells you
nothing. Raise with the stderr tail included.

See also [[windows-path-ffmpeg-is-imagemagick-pin-gyan-8-x-for-xfade]], which
hit the same binary from the xfade side.
