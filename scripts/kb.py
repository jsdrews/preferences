#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Maintain the preferences bundle in kb/. Run through the Taskfile.

    kb.py new <path> --title T --axis A --topic K [--type T] [--strength S]
    kb.py touch [paths…]      bump generated.at on concepts changed since HEAD
    kb.py verify <paths…>     stamp verified: <x-pref-owner>, status: stable
    kb.py index [--check]     regenerate index lists from frontmatter
    kb.py log <message>       add an entry under today's date in log.md
    kb.py check               frontmatter, reserved files, links, footnotes, topics
    kb.py title               print the bundle's title (root index)
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import posixpath
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KB = ROOT / "kb"
AXES = ("practices", "stack", "infra")
TYPES = {"practices": "Practice", "stack": "Stack Choice", "infra": "Infrastructure Choice"}
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"^\s*(```|~~~)")


def owner() -> str:
    """The bundle's owner, from x-pref-owner on the root index."""
    fm, _ = read(KB / "index.md")
    o = fm.get("x-pref-owner")
    if not o:
        sys.exit("kb/index.md has no x-pref-owner (e.g. x-pref-owner: \"human:<you>\")")
    return o


def author() -> str:
    """Who is writing: $KB_AUTHOR, else the pi model, else the owner."""
    if os.environ.get("KB_AUTHOR"):
        return os.environ["KB_AUTHOR"]
    if os.environ.get("PI_MODEL"):
        return f"pi/{os.environ['PI_MODEL']}"
    return owner()


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def concepts() -> list[Path]:
    return sorted(p for p in KB.rglob("*.md")
                  if p.name not in ("index.md", "log.md")
                  and not any(x.startswith(".") for x in p.relative_to(KB).parts))


def read(p: Path) -> tuple[dict, str]:
    text = p.read_text()
    if not text.startswith("---\n"):
        return {}, text
    _, fm, body = text.split("---\n", 2)
    return yaml.safe_load(fm) or {}, body


# Key order keeps diffs readable: identity, then trust, then provenance, then extensions.
ORDER = ["type", "title", "description", "tags", "status", "superseded_by",
         "generated", "verified", "stale_after", "sources"]


def write(p: Path, fm: dict, body: str) -> None:
    out = {k: fm[k] for k in ORDER if k in fm}
    out.update({k: v for k, v in fm.items() if k not in out})
    p.write_text("---\n" + yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=1000)
                 + "---\n" + body)


def rel(p: Path) -> str:
    return p.relative_to(KB).as_posix()


# ------------------------------------------------------------------ new

def cmd_new(a) -> int:
    path = KB / (a.path if a.path.endswith(".md") else a.path + ".md")
    if path.exists():
        sys.exit(f"{rel(path)} exists")
    axis = a.axis or rel(path).split("/")[0]
    if axis not in AXES:
        sys.exit(f"axis must be one of {AXES}")
    taken = {read(p)[0].get("x-pref-topic"): rel(p) for p in concepts()}
    if a.topic in taken:
        sys.exit(f"topic {a.topic!r} is already used by {taken[a.topic]}")
    fm = {"type": a.type or TYPES[axis], "title": a.title, "description": a.description or "TODO",
          "tags": a.tags.split(",") if a.tags else [], "status": "draft",
          "generated": {"by": a.by or author(), "at": now()},
          "sources": [{"id": "interview", "resource": "/log.md", "title": "Preference interview (see log.md)"}],
          "x-pref-topic": a.topic, "x-pref-axis": axis, "x-pref-strength": a.strength}
    body = (f"\n# {a.title}\n\n- TODO: the preference, as rules an agent can follow.\n\n"
            "**Why:** TODO, if given.\n\n## Recorded answer\n\n> TODO: the answer, verbatim.[^interview]\n\n"
            "[^interview]: Preference interview\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    write(path, fm, body)
    print(f"created {rel(path)}; run `task kb:index` after filling it in")
    return 0


# ------------------------------------------------------------------ touch / verify

TRUST_KEYS = ("generated", "verified", "status")


def head_version(p: Path) -> tuple[dict, str] | None:
    out = subprocess.run(["git", "show", f"HEAD:{p.relative_to(ROOT).as_posix()}"], cwd=ROOT,
                         capture_output=True, text=True)
    if out.returncode != 0:
        return None
    _, fm, body = out.stdout.split("---\n", 2)
    return yaml.safe_load(fm) or {}, body


def needs_touch(p: Path) -> bool:
    """True when the concept's content differs from HEAD and this change
    hasn't already bumped generated.at. Trust fields are ignored in the
    comparison, so verifying a concept never makes it look edited."""
    head = head_version(p)
    if head is None:
        return False  # new or untracked: `kb:new` already set generated.at
    hfm, hbody = head
    fm, body = read(p)
    strip = lambda d: {k: v for k, v in d.items() if k not in TRUST_KEYS}
    if strip(fm) == strip(hfm) and body == hbody:
        return False
    return (fm.get("generated") or {}).get("at") == (hfm.get("generated") or {}).get("at")


def cmd_touch(a) -> int:
    # OKF: generated.at is the last meaningful change, and a verification
    # older than it no longer counts. Touching an edited concept is how an
    # edit honestly drops it back to unverified until it is reviewed again.
    paths = [KB / p for p in a.paths] if a.paths else [p for p in concepts() if needs_touch(p)]
    for p in paths:
        fm, body = read(p)
        fm.setdefault("generated", {"by": author()})["at"] = now()
        write(p, fm, body)
        print(f"touched {rel(p)}")
    if not paths:
        print("no edited concepts to touch")
    return 0


def cmd_verify(a) -> int:
    stamp, who = now(), owner()
    for name in a.paths:
        p = KB / name
        targets = sorted(x for x in p.rglob("*.md") if x in set(concepts())) if p.is_dir() else [p]
        for t in targets:
            fm, body = read(t)
            fm["status"] = "stable"
            fm["verified"] = {"by": who, "at": stamp}
            write(t, fm, body)
            print(f"verified {rel(t)}")
    return 0


# ------------------------------------------------------------------ index

GEN_START, GEN_END = "<!-- kb:index -->", "<!-- /kb:index -->"
TOP_START, TOP_END = "<!-- kb:topics -->", "<!-- /kb:topics -->"


def listing(d: Path) -> str:
    lines = []
    for sub in sorted(x for x in d.iterdir() if x.is_dir() and not x.name.startswith(".")):
        idx = sub / "index.md"
        title = sub.name
        desc = ""
        if idx.exists():
            text = idx.read_text()
            m = re.search(r"^# (.+)$", text, re.M)
            title = m.group(1).strip() if m else sub.name
            para = re.split(r"\n\s*\n", text.split(GEN_START)[0].split("\n", 1)[-1].strip())[0]
            desc = " ".join(para.split()) if para and not para.startswith(("-", "<!--")) else ""
            # Links in the intro are relative to the subdirectory; as plain
            # text the description reads the same from the parent.
            desc = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", desc)
        lines.append(f"- [{title}](./{sub.name}/index.md)" + (f" - {desc}" if desc else ""))
    files = [x for x in d.glob("*.md") if x.name not in ("index.md", "log.md")]
    for f in sorted(files, key=lambda x: (read(x)[0].get("title") or x.stem).lower()):
        fm, _ = read(f)
        lines.append(f"- [{fm.get('title', f.stem)}](./{f.name})"
                     + (f" - {fm['description']}" if fm.get("description") else ""))
    return "\n".join(lines)


def topics_block() -> str:
    rows = sorted((read(p)[0].get("x-pref-topic"), read(p)[0].get("x-pref-axis")) for p in concepts())
    return "\n".join(f"- `{t}` ({ax})" for t, ax in rows if t)


def replace_block(text: str, start: str, end: str, content: str, after_intro: bool) -> str:
    block = f"{start}\n{content}\n{end}"
    if start in text:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, text, flags=re.S)
    if after_intro:  # first run on a hand-written index: replace its list with the block
        head, _, _ = text.partition("\n- [")
        return head.rstrip() + "\n\n" + block + "\n"
    return text.rstrip() + "\n\n" + block + "\n"


def cmd_index(a) -> int:
    stale = []
    for d in sorted({p.parent for p in concepts()} | {x for x in KB.rglob("*") if x.is_dir()} | {KB}):
        if any(x.startswith(".") for x in d.relative_to(KB).parts):
            continue
        idx = d / "index.md"
        old = idx.read_text() if idx.exists() else f"# {d.name}\n"
        new = old
        if d == KB:
            new = replace_block(new, TOP_START, TOP_END, topics_block(), after_intro=False)
        new = replace_block(new, GEN_START, GEN_END, listing(d), after_intro=(d != KB))
        if new != old:
            stale.append(rel(idx) if idx.exists() else rel(d) + "/index.md")
            if not a.check:
                idx.write_text(new)
    if a.check and stale:
        print("stale indexes (run `task kb:index`):\n  " + "\n  ".join(stale))
        return 1
    print("indexes up to date" if not stale else f"updated {len(stale)} index(es)")
    return 0


# ------------------------------------------------------------------ log

def cmd_log(a) -> int:
    p = KB / "log.md"
    text = p.read_text() if p.exists() else "# Update Log\n"
    today = dt.date.today().isoformat()
    entry = f"- {' '.join(a.message)}"
    if f"\n## {today}\n" in text:
        text = text.replace(f"\n## {today}\n", f"\n## {today}\n{entry}\n", 1)
    else:
        head, _, rest = text.partition("\n## ")
        text = f"{head.rstrip()}\n\n## {today}\n{entry}\n" + (f"\n## {rest}" if rest else "")
    p.write_text(text)
    print(f"logged under {today}")
    return 0


# ------------------------------------------------------------------ check

def cmd_check(a) -> int:
    errors, warnings = [], []
    topics: dict[str, str] = {}
    files = [p for p in KB.rglob("*.md") if not any(x.startswith(".") for x in p.relative_to(KB).parts)]
    for p in files:
        r = rel(p)
        text = p.read_text()
        if p.name in ("index.md", "log.md"):
            if text.startswith("---\n") and r != "index.md":
                errors.append(f"{r}: reserved file has frontmatter")
        else:
            try:
                fm, body = read(p)
            except yaml.YAMLError as e:
                errors.append(f"{r}: unparseable frontmatter: {e}")
                continue
            if not fm.get("type"):
                errors.append(f"{r}: no type")
            t = fm.get("x-pref-topic")
            if not t:
                warnings.append(f"{r}: no x-pref-topic")
            elif t in topics:
                errors.append(f"{r}: topic {t!r} also used by {topics[t]}")
            else:
                topics[t] = r
            ids = {s.get("id") for s in fm.get("sources") or []}
            refs = set(re.findall(r"\[\^([^\]]+)\](?!:)", body))
            defs = set(re.findall(r"^\[\^([^\]]+)\]:", body, re.M))
            for x in sorted(refs - defs):
                errors.append(f"{r}: footnote [^{x}] has no definition")
            for x in sorted(refs - ids):
                warnings.append(f"{r}: footnote [^{x}] matches no sources id")
            g, v = fm.get("generated") or {}, fm.get("verified") or {}
            if v and g and str(v.get("at")) < str(g.get("at")):
                warnings.append(f"{r}: edited after its review (re-verify)")
        fence = False
        for line in text.split("\n"):
            if FENCE.match(line):
                fence = not fence
                continue
            if fence:
                continue
            for target in LINK.findall(line):
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                path = target.split("#")[0]
                res = posixpath.normpath(path.lstrip("/") if path.startswith("/")
                                         else posixpath.join(posixpath.dirname(r), path))
                if not res.startswith("..") and not (KB / res).exists():
                    errors.append(f"{r}: broken link {target}")
    # The shipped skills send agents to named sections of the root index; a
    # renamed heading would leave them pointing at nothing.
    headings = re.findall(r"^#{1,6} (.+)$", (KB / "index.md").read_text(), re.M)
    # Only the prefs-* skills target this bundle; kb-use speaks about any bundle.
    for sk in sorted((ROOT / "skills").glob("prefs-*/SKILL.md")):
        text = " ".join(sk.read_text().split())
        for names in re.findall(r"\*\*([A-Z][^*]+)\*\*((?: and \*\*[A-Z][^*]+\*\*)*) sections?", text):
            for name in [names[0]] + re.findall(r"\*\*([^*]+)\*\*", names[1]):
                if not any(h.startswith(name) for h in headings):
                    errors.append(f"{sk.relative_to(ROOT)}: sends agents to a '{name}' section kb/index.md lacks")
    for w in warnings:
        print("warn ", w)
    for e in errors:
        print("error", e)
    n = len([p for p in files if p.name not in ("index.md", "log.md")])
    print(f"{n} concepts, {len(topics)} topics: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("path")
    n.add_argument("--title", required=True)
    n.add_argument("--topic", required=True)
    n.add_argument("--axis", choices=AXES)
    n.add_argument("--type")
    n.add_argument("--description")
    n.add_argument("--tags")
    n.add_argument("--strength", default="default", choices=("strong", "default", "mild"))
    n.add_argument("--by", help="generated.by actor (default: $KB_AUTHOR, the pi model, or the owner)")
    t = sub.add_parser("touch")
    t.add_argument("paths", nargs="*")
    v = sub.add_parser("verify")
    v.add_argument("paths", nargs="+")
    i = sub.add_parser("index")
    i.add_argument("--check", action="store_true")
    lg = sub.add_parser("log")
    lg.add_argument("message", nargs="+")
    sub.add_parser("check")
    sub.add_parser("title")
    a = ap.parse_args()
    if a.cmd == "title":
        print(read(KB / "index.md")[0].get("title", "kb"))
        return 0
    return {"new": cmd_new, "touch": cmd_touch, "verify": cmd_verify,
            "index": cmd_index, "log": cmd_log, "check": cmd_check}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
