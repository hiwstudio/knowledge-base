#!/usr/bin/env python3
"""Knowledge engine for all agents. Protocol lives in README.md.

  py kb.py find <query>     search before you work
  py kb.py add --title ...  record what you learned (stdin = body)
  py kb.py brief            compact index, for SessionStart hooks
  py kb.py index            rebuild INDEX.md
  py kb.py capture --agent  hook-called, zero-token raw capture
  py kb.py dataset          notes -> training jsonl
  py kb.py selftest
"""
import argparse, datetime, json, pathlib, re, sys

# Windows defaults these pipes to the ANSI codepage; agents pipe UTF-8 in and hooks read UTF-8 out.
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stdin.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(__file__).resolve().parent
FIELDS =("title", "tags", "project", "agent", "confidence", "supersedes", "created", "updated")


def notes_dir():
    return ROOT / "notes"


def today():
    return datetime.date.today().isoformat()


def slugify(text):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.lower())).strip("-")[:60]


def parse(path):
    """Split a note into (meta dict, body). tags always a list."""
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            body = text[end + 4:].lstrip("\n")
    meta["tags"] = [t.strip() for t in re.split(r"[,\[\]]", meta.get("tags", "")) if t.strip()]
    meta.setdefault("title", path.stem)
    return meta, body


def dump(path, meta, body):
    lines = ["---"]
    for k in FIELDS:
        v = meta.get(k)
        if k == "tags":
            v = ", ".join(v) if v else ""
        if v:
            lines.append(f"{k}: {v}")
    lines += ["---", "", body.rstrip(), ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def all_notes():
    return sorted(notes_dir().glob("*.md"))


def cmd_add(args):
    body = args.body if args.body else sys.stdin.read()
    if not body.strip():
        sys.exit("refusing to write an empty note")
    path = notes_dir() / f"{slugify(args.title)}.md"
    tags = [t.strip() for t in (args.tags or "").split(",") if t.strip()]
    if path.exists():
        # Knowledge evolves in place — never a second file on the same topic.
        meta, old = parse(path)
        meta["tags"] = sorted(set(meta["tags"]) | set(tags))
        meta["updated"] = today()
        if args.supersedes:
            meta["supersedes"] = args.supersedes
        body = f"{old.rstrip()}\n\n## Update {today()} ({args.agent})\n\n{body.strip()}"
        action = "updated"
    else:
        meta = {"title": args.title, "tags": tags, "project": args.project, "agent": args.agent,
                "confidence": args.confidence, "supersedes": args.supersedes,
                "created": today(), "updated": today()}
        action = "added"
    notes_dir().mkdir(parents=True, exist_ok=True)
    dump(path, meta, body)
    cmd_index(args)
    print(f"{action}: {path}")


def cmd_find(args):
    terms = [t.lower() for t in args.query]
    hits = []
    for path in all_notes():
        meta, body = parse(path)
        hay_title = (meta["title"] + " " + path.stem).lower()
        hay_tags = " ".join(meta["tags"] + [meta.get("project", "")]).lower()
        hay_body = body.lower()
        score = sum(3 * (t in hay_title) + 2 * (t in hay_tags) + (t in hay_body) for t in terms)
        if score:
            hits.append((score, meta, body, path))
    for score, meta, body, path in sorted(hits, key=lambda h: -h[0])[:args.limit]:
        rel = path.relative_to(ROOT).as_posix()
        print(f"\n## {meta['title']}  [{', '.join(meta['tags'])}]  ({rel})")
        print(body.strip()[:args.chars])
    if not hits:
        print("no matches — this is new ground, record what you learn.")


def cmd_index(args):
    rows = []
    for path in all_notes():
        meta, _ = parse(path)
        bits = [b for b in (", ".join(meta["tags"]), meta.get("project"), meta.get("confidence")) if b]
        rows.append((meta.get("updated", ""), f"- [{meta['title']}](notes/{path.name}) — {' · '.join(bits)}"))
    body = "\n".join(r[1] for r in sorted(rows, reverse=True))
    (ROOT / "INDEX.md").write_text(
        f"# Knowledge index\n\n{len(rows)} notes · rebuilt {today()}\n"
        f"Search with `py kb.py find <terms>` — do not read every note.\n\n{body}\n", encoding="utf-8")


def cmd_brief(args):
    index = ROOT / "INDEX.md"
    if not index.exists():
        cmd_index(args)
    lines = index.read_text(encoding="utf-8").splitlines()
    print("\n".join(lines[:args.limit]))
    if len(lines) > args.limit:
        print(f"... {len(lines) - args.limit} more — `py {ROOT / 'kb.py'} find <terms>`")


def cmd_capture(args):
    """Called from agent hooks. Costs no tokens, must never fail loudly."""
    try:
        raw = "" if sys.stdin.isatty() else sys.stdin.read()
        try:
            payload = json.loads(raw) if raw.strip() else {}
        except ValueError:
            payload = {"raw": raw[:2000]}
        rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "agent": args.agent,
               "event": payload.get("hook_event_name", args.event), "cwd": payload.get("cwd") or str(pathlib.Path.cwd()),
               "session": payload.get("session_id"), "transcript": payload.get("transcript_path")}
        INBOX = ROOT / "inbox"
        INBOX.mkdir(parents=True, exist_ok=True)
        with (INBOX / f"{datetime.date.today():%Y-%m}.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({k: v for k, v in rec.items() if v is not None}) + "\n")
    except Exception:
        pass


def cmd_dataset(args):
    out = pathlib.Path(args.out)
    n = 0
    with out.open("w", encoding="utf-8") as f:
        for path in all_notes():
            meta, body = parse(path)
            if not args.all and meta.get("confidence") == "low":
                continue
            ctx = " ".join(filter(None, [meta.get("project"), " ".join(meta["tags"])]))
            f.write(json.dumps({
                "messages": [{"role": "user", "content": f"{meta['title']}? (context: {ctx})"},
                             {"role": "assistant", "content": body.strip()}],
                "meta": {k: meta.get(k) for k in ("project", "tags", "agent", "confidence", "updated")},
            }, ensure_ascii=False) + "\n")
            n += 1
    print(f"{n} examples -> {out}")


def cmd_selftest(args):
    global ROOT
    import tempfile
    real = ROOT
    with tempfile.TemporaryDirectory() as tmp:
        ROOT = pathlib.Path(tmp)
        ns = argparse.Namespace(title="Tailwind themes need CSS variables", tags="css, tailwind",
                                project="G4L", agent="selftest", confidence="high", supersedes=None,
                                body="Design tokens -> CSS variables -> Tailwind config.")
        cmd_add(ns)
        path = notes_dir() / "tailwind-themes-need-css-variables.md"
        meta, body = parse(path)
        assert meta["tags"] == ["css", "tailwind"], meta
        assert meta["confidence"] == "high" and "Design tokens" in body

        ns.body = "Avoid deeply nested utilities."
        cmd_add(ns)  # same title again -> merge, not a second file
        assert len(all_notes()) == 1, "duplicate note created"
        meta, body = parse(path)
        assert "Design tokens" in body and "Avoid deeply nested" in body, body

        assert "tailwind-themes" in (ROOT / "INDEX.md").read_text(encoding="utf-8")
        cmd_dataset(argparse.Namespace(out=ROOT / "d.jsonl", all=False))
        rec = json.loads((ROOT / "d.jsonl").read_text(encoding="utf-8").splitlines()[0])
        assert rec["messages"][1]["content"].startswith("Design tokens"), rec
        assert slugify("Next.js App Router — why?") == "next-js-app-router-why"
    ROOT = real
    print("selftest ok")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="record knowledge (body on stdin)")
    a.add_argument("--title", required=True)
    a.add_argument("--tags", default="")
    a.add_argument("--project", default="")
    a.add_argument("--agent", default="unknown")
    a.add_argument("--confidence", default="medium", choices=["low", "medium", "high"])
    a.add_argument("--supersedes", default=None)
    a.add_argument("--body", default=None)
    a.set_defaults(func=cmd_add)

    f = sub.add_parser("find", help="search before working")
    f.add_argument("query", nargs="+")
    f.add_argument("--limit", type=int, default=5)
    f.add_argument("--chars", type=int, default=900)
    f.set_defaults(func=cmd_find)

    b = sub.add_parser("brief", help="compact index for session start")
    b.add_argument("--limit", type=int, default=40)
    b.set_defaults(func=cmd_brief)

    sub.add_parser("index", help="rebuild INDEX.md").set_defaults(func=cmd_index)

    c = sub.add_parser("capture", help="hook-called raw capture")
    c.add_argument("--agent", default="unknown")
    c.add_argument("--event", default="")
    c.set_defaults(func=cmd_capture)

    d = sub.add_parser("dataset", help="export training jsonl")
    d.add_argument("--out", default=str(ROOT / "dataset.jsonl"))
    d.add_argument("--all", action="store_true", help="include low-confidence notes")
    d.set_defaults(func=cmd_dataset)

    sub.add_parser("selftest").set_defaults(func=cmd_selftest)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
