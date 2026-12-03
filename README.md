# Knowledge Engine — shared brain for every agent

One knowledge base, owned by the user, used by Claude Code, Codex, PI, Gemini/Antigravity,
and any future agent or local model. Agents come and go; this folder is the asset.

**Every agent follows the same two rules. There are only two.**

## 1. Before non-trivial work — search

```
py C:\Users\ALLTRON\knowledge\kb.py find <terms>
```

Terms = the technology, project, or problem in front of you (`remotion render windows`,
`luxury landing page`, `telegram approval gate`). If there's a hit, apply it — do not
re-derive or re-litigate a settled decision. No hit means new ground: rule 2 applies harder.

## 2. After work that taught you something — record it

```
py C:\Users\ALLTRON\knowledge\kb.py add --title "<the lesson in one sentence>" \
   --tags remotion,windows --project HIWstudio --agent claude-code --confidence high
<body on stdin>
```

Title is the lesson itself, not a topic: "Remotion concurrency above 3 thrashes 16GB RAM",
not "Remotion notes". Body is 3–10 lines:

```
What: the finding
Why: the mechanism, so it transfers instead of being cargo-culted
Use when: the trigger that should make a future agent reach for this
Evidence: the command, output, or link that proves it
```

**Adding a title that already exists appends an update to that note — it never creates a
second file.** That is how knowledge evolves instead of piling up. Superseding an older
approach? Same title, plus `--supersedes <old-slug>`.

### What earns a note

Patterns · decisions and *why* the alternative lost · bugs and their root cause ·
workflows that worked · the user's preferences and taste · failed experiments (these are
worth as much as successes) · research findings.

### What does not

Secrets. Task state or TODOs. Raw code dumps or transcripts. Anything a competent agent
already knows. A note earns a file only if a fresh session would plausibly get it wrong.

## Layout

```
notes/        one .md per lesson, flat, tagged. The knowledge.
INDEX.md      generated — one line per note. Read this, not every note.
inbox/        raw session captures written by hooks. Zero tokens, no thinking.
dataset.jsonl generated on demand for training the local model.
kb.py         the whole engine.
```

Flat and tagged, not foldered by category: a note about a Remotion render bug on Windows
for HIWstudio belongs to three categories and no folder tree survives that. Tags do.

## Commands

| | |
|---|---|
| `find <terms>` | search notes (title/tags weighted over body) |
| `add --title ...` | write or evolve a note; rebuilds the index |
| `brief` | compact index — what SessionStart hooks inject |
| `index` | rebuild `INDEX.md` |
| `dataset [--all]` | notes → chat-format JSONL for fine-tuning |
| `capture --agent X` | hook-called raw capture; never call by hand |
| `selftest` | asserts the add/merge/index/dataset path still works |

## Distillation

When a tag grows past ~20 notes, one pass: read them, write one master note under a title
that says the whole thing, delete the ones it absorbs. The base gets *smaller* as it gets
smarter. This is a deliberate manual step — automating a merge that silently drops a
hard-won detail is worse than doing it by hand twice a year.

<!-- ponytail: search is substring scoring over a flat dir. Fine to a few hundred notes;
     if find starts missing obvious hits, add embeddings then, not before. -->

## Install on another computer

```powershell
git clone https://github.com/hiwstudio/knowledge-base.git "$HOME\knowledge"
```

Clone into that folder: other systems and the docs refer to it there. Docs were written on a
machine whose home is `C:\Users\ALLTRON`; read that as your own home folder. Secrets, tokens
and local data are not in this repo. To install every system at once, see
[alltron-systems](https://github.com/hiwstudio/alltron-systems).
