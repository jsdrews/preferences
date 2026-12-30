#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Build one OKF bundle out of the bundles in other repos.

    aggregate.py <dir> add <git-url | local path>… [--name N] [--ref R] [--path P]
    aggregate.py <dir> sync [name…]
    aggregate.py <dir> remove <name>
    aggregate.py <dir> list

<dir> is the aggregate. It is itself a valid OKF bundle:

    <dir>/index.md       generated: bundle metadata, how to use it, the bundles
    <dir>/log.md         generated: one entry per add, sync and remove
    <dir>/bundles.yaml   the manifest (edit by hand only to change a ref)
    <dir>/.sources/<n>/  sparse git clones of each source repo (outside the bundle)
    <dir>/<n>/           a copy of the source bundle, adapted to live inside this one

Why copy and adapt instead of nesting the clone: OKF forbids frontmatter on a
subdirectory index.md (§8), and a nested bundle's root-relative links ("/x")
would resolve from the aggregate's root (§6). So each copy's root frontmatter
moves into <n>/bundle.md, and its "/x" links become "/<n>/x". The copies are
derived data: rebuilt from the clones on every sync, never edited.

A local path works too. A git repo is cloned like a remote, so the aggregate
gets its committed state and sync follows new commits. A plain directory is
copied as it stands, and sync re-copies it, tracking a content fingerprint in
place of a commit.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

TOOL = "kb-aggregate/0.1"
PATH_KEYS = {"resource", "computation", "superseded_by"}  # OKF path fields (§6.2)
FENCE = re.compile(r"^\s*(```|~~~)")
ROOT_LINK = re.compile(r"(\]\()/(?!/)")

USAGE = """\
This is an aggregate: one bundle built from bundles kept in other repos. Each
bundle below keeps its own index, log and rules; start at its index.

**Using it in a session**

1. Read this page, then the root index of each bundle relevant to the task.
   Follow links to concepts; open only what you need.
2. Apply each bundle's own rules for combining with others (a preferences
   bundle, for example, says which of its parts are defaults and how other
   bundles override it).
3. Cite the concept paths you relied on. If no bundle covers something, say so
   and ask rather than guess.
4. Don't edit anything here. Bundles are copies, rebuilt on every sync; change
   a bundle in its source repo (linked from its `bundle.md`)."""


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def git(*args: str, cwd: Path | None = None) -> str:
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout.strip()


def split_fm(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    _, fm, body = text.split("---\n", 2)
    return yaml.safe_load(fm) or {}, body


def dump_fm(fm: dict, body: str) -> str:
    return "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=1000) + "---\n" + body


# ------------------------------------------------------------------ manifest

class Aggregate:
    def __init__(self, root: Path):
        self.root = root.expanduser().resolve()
        self.manifest = self.root / "bundles.yaml"

    def load(self) -> dict:
        if self.manifest.exists():
            return yaml.safe_load(self.manifest.read_text()) or {}
        return {"title": "Knowledge aggregate",
                "description": "Bundles collected from several repos. Start here and follow links into each bundle.",
                "bundles": []}

    def save(self, m: dict) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        self.manifest.write_text(
            "# Bundles in this aggregate. Written by the tool; change `ref` here to pin a branch or tag.\n"
            + yaml.safe_dump(m, sort_keys=False, allow_unicode=True, width=1000))

    def src(self, name: str) -> Path:
        return self.root / ".sources" / name

    def dest(self, name: str) -> Path:
        return self.root / name


# ------------------------------------------------------------------ fetching

def local_dir(url: str) -> Path | None:
    p = Path(url[7:] if url.startswith("file://") else url).expanduser()
    return p.resolve() if p.is_dir() else None


def is_git_repo(p: Path) -> bool:
    return subprocess.run(["git", "rev-parse", "--git-dir"], cwd=p, capture_output=True).returncode == 0


def fingerprint(d: Path) -> str:
    """Stands in for a commit when the source is a plain directory."""
    h = hashlib.sha256()
    for p in sorted(x for x in d.rglob("*") if x.is_file()
                    and not any(part.startswith(".") for part in x.relative_to(d).parts)):
        h.update(p.relative_to(d).as_posix().encode() + b"\0" + p.read_bytes())
    return h.hexdigest()


def find_bundle_dir(d: Path) -> str:
    """The same rule as find_bundle_path, for a directory on disk."""
    if (d / "kb" / "index.md").exists():
        return "kb"
    for idx in sorted(d.rglob("index.md"), key=lambda p: len(p.relative_to(d).parts)):
        if any(part.startswith(".") for part in idx.relative_to(d).parts):
            continue
        head_ = idx.read_text()[:2000]
        if head_.startswith("---\n") and re.search(r"^okf_version:", head_, re.M):
            r = idx.parent.relative_to(d).as_posix()
            return r or "."
    sys.exit("no OKF bundle found: expected kb/index.md, or an index.md with okf_version")


def public_url(entry: dict) -> str:
    """Where readers can find the source. A local repo with an origin remote
    is linked by that remote, so a shared aggregate holds no local paths."""
    if entry.get("kind") in ("git-local", "dir"):
        loc = Path(entry["url"])
        if entry["kind"] == "git-local" and loc.exists():
            r = subprocess.run(["git", "remote", "get-url", "origin"], cwd=loc, capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip():
                origin = r.stdout.strip()
                return repo_web_url(origin) if not local_dir(origin) else Path(origin).resolve().as_uri()
        # A bare "/path" would be a bundle-root path under OKF §6, so a local
        # source is written as a file:// URI.
        return Path(entry["url"]).as_uri()
    return repo_web_url(entry["url"])


def find_bundle_path(clone: Path) -> str:
    """kb/ if the repo has one, otherwise the shallowest directory whose
    index.md declares okf_version."""
    tree = git("ls-tree", "-r", "--name-only", "HEAD", cwd=clone).splitlines()
    if "kb/index.md" in tree:
        return "kb"
    candidates = sorted((p for p in tree if p.endswith("index.md")), key=lambda p: p.count("/"))
    for p in candidates:
        head = git("show", f"HEAD:{p}", cwd=clone)[:2000]
        if head.startswith("---\n") and re.search(r"^okf_version:", head, re.M):
            return str(Path(p).parent) if "/" in p else "."
    sys.exit("no OKF bundle found: expected kb/index.md, or an index.md with okf_version")


def clone(url: str, dest: Path, ref: str | None) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    args = ["clone", "--quiet", "--filter=blob:none", "--sparse"]
    if ref:
        args += ["--branch", ref]
    git(*args, url, str(dest))


def checkout(clone_dir: Path, path: str) -> None:
    if path != ".":
        git("sparse-checkout", "set", path, cwd=clone_dir)
    else:
        git("sparse-checkout", "disable", cwd=clone_dir)


def head(clone_dir: Path) -> str:
    return git("rev-parse", "HEAD", cwd=clone_dir)


# ------------------------------------------------------------------ copy + adapt

def prefix_paths(obj, name: str):
    """Rewrite root-relative path fields ("/x") to "/<name>/x", recursively."""
    if isinstance(obj, dict):
        return {k: (f"/{name}{v}" if k in PATH_KEYS and isinstance(v, str) and v.startswith("/")
                    and not v.startswith("//") else prefix_paths(v, name)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [prefix_paths(x, name) for x in obj]
    return obj


def prefix_links(body: str, name: str) -> str:
    out, fence = [], False
    for line in body.split("\n"):
        if FENCE.match(line):
            fence = not fence
        elif not fence:
            line = ROOT_LINK.sub(lambda m: f"{m.group(1)}/{name}/", line)
        out.append(line)
    return "\n".join(out)


def build_copy(agg: Aggregate, entry: dict) -> int:
    name = entry["name"]
    base = Path(entry["url"]) if entry.get("kind") == "dir" else agg.src(name)
    source = base / entry["path"] if entry["path"] != "." else base
    dest = agg.dest(name)
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(source, dest, ignore=shutil.ignore_patterns(".*"))
    concepts = 0
    for p in dest.rglob("*.md"):
        fm, body = split_fm(p.read_text())
        body = prefix_links(body, name)
        if p == dest / "index.md":
            write_bundle_md(dest, entry, fm)
            p.write_text(body.lstrip("\n"))
            continue
        if p.name not in ("index.md", "log.md") and fm:
            concepts += 1
        p.write_text(dump_fm(prefix_paths(fm, name), body) if fm else body)
    return concepts


def repo_web_url(url: str) -> str:
    m = re.match(r"(?:git@|https://)([^:/]+)[:/](.+?)(?:\.git)?/?$", url)
    return f"https://{m.group(1)}/{m.group(2)}" if m else url


def write_bundle_md(dest: Path, entry: dict, root_fm: dict) -> None:
    web = public_url(entry)
    sub = "" if entry["path"] == "." else f"/{entry['path']}"
    tree = (f"{web}/tree/{entry['commit']}{sub}" if web.startswith("https://")
            else f"{web}{sub}")
    fm = {"type": "Bundle",
          "title": root_fm.get("title") or entry["name"],
          "description": root_fm.get("description") or f"The {entry['name']} bundle.",
          "resource": tree,
          "generated": {"by": TOOL, "at": now()},
          "sources": [{"id": "source", "resource": tree,
                       "title": f"{entry['name']} @ {entry['commit'][:7]}"}]}
    for k, v in root_fm.items():  # okf_version, license, x-* keys: keep them visible
        if k not in ("title", "description"):
            fm[f"x-bundle-{k}" if not k.startswith("x-") else k] = v
    body = (f"\n# {fm['title']}\n\n{fm['description']}\n\n"
            f"Copied from [{web}]({tree}) at `{entry['commit'][:7]}` (ref `{entry['ref']}`), "
            f"bundle path `{entry['path']}`. Start at its [index](./index.md). Change it in the "
            f"source repo; this copy is rebuilt on every sync.[^source]\n\n"
            f"[^source]: {entry['name']} @ {entry['commit'][:7]}\n")
    (dest / "bundle.md").write_text(dump_fm(fm, body))


def snapshot(dest: Path) -> dict[str, str]:
    """Concept path -> content hash, ignoring the files the tool writes."""
    if not dest.exists():
        return {}
    out = {}
    for p in dest.rglob("*.md"):
        r = p.relative_to(dest).as_posix()
        if p.name in ("index.md", "log.md") or (p.name == "bundle.md" and p.parent == dest):
            continue
        text = re.sub(r"^generated:\n(?:  .*\n)+", "", p.read_text(), count=1, flags=re.M)
        out[r] = hashlib.sha256(text.encode()).hexdigest()
    return out


def diff(before: dict, after: dict) -> tuple[list, list, list]:
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(k for k in set(before) & set(after) if before[k] != after[k])
    return added, removed, changed


# ------------------------------------------------------------------ index + log

def write_index(agg: Aggregate, m: dict) -> None:
    fm = {"okf_version": "0.3", "title": m["title"], "description": m["description"]}
    lines = [f"# {m['title']}", "", USAGE, "", "## Bundles", ""]
    for e in sorted(m["bundles"], key=lambda e: e["name"]):
        bfm, _ = split_fm((agg.dest(e["name"]) / "bundle.md").read_text())
        lines.append(f"- [{bfm['title']}](./{e['name']}/index.md) - {bfm['description']} "
                     f"([source]({public_url(e)}) @ `{e['commit'][:7]}`, "
                     f"[about](./{e['name']}/bundle.md))")
    if not m["bundles"]:
        lines.append("_No bundles yet. Add one with `task agg:add`._")
    (agg.root / "index.md").write_text("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True,
                                       width=1000) + "---\n\n" + "\n".join(lines) + "\n")


def log(agg: Aggregate, entries: list[str]) -> None:
    if not entries:
        return
    p = agg.root / "log.md"
    text = p.read_text() if p.exists() else "# Update Log\n"
    today = dt.date.today().isoformat()
    block = "\n".join(f"- {e}" for e in entries)
    if f"\n## {today}\n" in text:
        text = text.replace(f"\n## {today}\n", f"\n## {today}\n{block}\n", 1)
    else:
        head_, _, rest = text.partition("\n## ")
        text = f"{head_.rstrip()}\n\n## {today}\n{block}\n" + (f"\n## {rest}" if rest else "")
    p.write_text(text)


def describe_change(name: str, old: str, new: str, d: tuple[list, list, list], web: str) -> str:
    added, removed, changed = d
    parts = [f"{len(x)} {w}" for x, w in ((added, "added"), (changed, "changed"), (removed, "removed")) if x]
    detail = "; ".join(f"{w}: " + ", ".join(f"`{x}`" for x in xs[:8]) + (" …" if len(xs) > 8 else "")
                       for xs, w in ((added, "added"), (changed, "changed"), (removed, "removed")) if xs)
    rng = (f"[`{old[:7]}..{new[:7]}`]({web}/compare/{old}...{new})" if web.startswith("https://")
           else f"`{old[:7]}..{new[:7]}`")
    return f"**Synced** `{name}` {rng}: " + (", ".join(parts) or "no concept changes") + (f". {detail}" if detail else "")


# ------------------------------------------------------------------ commands

def cmd_add(agg: Aggregate, a) -> int:
    if len(a.urls) > 1 and a.name:
        sys.exit("--name needs a single source")
    failed = []
    for url in a.urls:
        a.url = url
        try:
            add_one(agg, a)
        except SystemExit as e:  # one bad source shouldn't stop the rest
            print(f"skipped {url}: {e}", file=sys.stderr)
            failed.append(url)
    if failed:
        print(f"{len(failed)} of {len(a.urls)} not added", file=sys.stderr)
    return 1 if failed else 0


def looks_local(url: str) -> bool:
    return url.startswith(("/", "~", "./", "../", "file://")) or url in (".", "..")


def add_one(agg: Aggregate, a) -> int:
    m = agg.load()
    local = local_dir(a.url)
    if not local and looks_local(a.url):
        sys.exit(f"no such directory: {a.url}")
    name = a.name or re.sub(r"\.git$", "", (local.name if local else
                            a.url.rstrip("/").split("/")[-1].split(":")[-1]))
    if any(e["name"] == name for e in m["bundles"]):
        sys.exit(f"{name} is already in this aggregate; use sync, or --name for a second copy")
    if agg.src(name).exists():
        shutil.rmtree(agg.src(name))
    if local and not is_git_repo(local):
        kind, url, ref = "dir", str(local), "-"
        path = a.path or find_bundle_dir(local)
        commit = fingerprint(local / path if path != "." else local)
    else:
        sub = None
        if local:
            # A folder inside a repo (e.g. <repo>/kb): clone the repo, and use
            # the folder as the bundle path.
            top = Path(git("rev-parse", "--show-toplevel", cwd=local)).resolve()
            if top != local:
                sub = local.relative_to(top).as_posix()
                local = top
        kind, url = ("git-local", str(local)) if local else ("git", a.url)
        clone(url, agg.src(name), a.ref)
        path = a.path or sub or find_bundle_path(agg.src(name))
        checkout(agg.src(name), path)
        ref = a.ref or git("rev-parse", "--abbrev-ref", "HEAD", cwd=agg.src(name))
        commit = head(agg.src(name))
    entry = {"name": name, "kind": kind, "url": url, "ref": ref, "path": path, "commit": commit,
             "synced_at": now()}
    n = build_copy(agg, entry)
    m["bundles"].append(entry)
    agg.save(m)
    write_index(agg, m)
    web = public_url(entry)
    src = f"[{web}]({web})" if web.startswith("https://") else f"`{web}`"
    log(agg, [f"**Added** `{name}` from {src} @ `{commit[:7]}` (path `{path}`, ref `{ref}`): {n} concepts"])
    print(f"added {name} ({kind}): {n} concepts from {path}/ @ {commit[:7]}")
    return 0


def cmd_sync(agg: Aggregate, a) -> int:
    m = agg.load()
    entries = []
    for e in m["bundles"]:
        if a.names and e["name"] not in a.names:
            continue
        if e.get("kind") == "dir":
            d = Path(e["url"])
            new = fingerprint(d / e["path"] if e["path"] != "." else d)
        else:
            s = agg.src(e["name"])
            if not s.exists():
                clone(e["url"], s, e["ref"])
                checkout(s, e["path"])
            git("fetch", "--quiet", "origin", e["ref"], cwd=s)
            git("checkout", "--quiet", "--detach", "FETCH_HEAD", cwd=s)
            new = head(s)
        if new == e["commit"] and agg.dest(e["name"]).exists():
            print(f"{e['name']}: up to date @ {new[:7]}")
            continue
        before = snapshot(agg.dest(e["name"]))
        old, e["commit"], e["synced_at"] = e["commit"], new, now()
        build_copy(agg, e)
        d = diff(before, snapshot(agg.dest(e["name"])))
        entries.append(describe_change(e["name"], old, new, d, public_url(e)))
        print(f"{e['name']}: {old[:7]} -> {new[:7]} "
              f"(+{len(d[0])} ~{len(d[2])} -{len(d[1])})")
    agg.save(m)
    write_index(agg, m)
    log(agg, entries)
    return 0


def cmd_remove(agg: Aggregate, a) -> int:
    m = agg.load()
    keep = [e for e in m["bundles"] if e["name"] != a.name]
    if len(keep) == len(m["bundles"]):
        sys.exit(f"{a.name} is not in this aggregate")
    for p in (agg.dest(a.name), agg.src(a.name)):
        if p.exists():
            shutil.rmtree(p)
    m["bundles"] = keep
    agg.save(m)
    write_index(agg, m)
    log(agg, [f"**Removed** `{a.name}`"])
    print(f"removed {a.name}")
    return 0


def cmd_list(agg: Aggregate, a) -> int:
    for e in agg.load()["bundles"]:
        print(f"{e['name']:20} {e.get('kind', 'git'):9} {e['commit'][:7]}  {e['ref']:10} {e['path']:6} {e['url']}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir", type=Path, help="the aggregate directory")
    sub = ap.add_subparsers(dest="cmd", required=True)
    ad = sub.add_parser("add")
    ad.add_argument("urls", nargs="+", metavar="source",
                    help="git URLs or local paths (git repos or plain directories)")
    ad.add_argument("--name", help="only with a single source")
    ad.add_argument("--ref", help="branch or tag (default: the remote's default branch)")
    ad.add_argument("--path", help="bundle directory in the repo (default: kb, else auto-detect)")
    sy = sub.add_parser("sync")
    sy.add_argument("names", nargs="*")
    rm = sub.add_parser("remove")
    rm.add_argument("name")
    sub.add_parser("list")
    a = ap.parse_args()
    if not str(a.dir).strip() or str(a.dir) == ".":
        sys.exit("no aggregate directory: set AGG=<dir> or export KB_AGGREGATE")
    agg = Aggregate(a.dir)
    # An aggregate is never inside a git repo it doesn't own: that would mix
    # copies of other repos' bundles into this one's history.
    inside = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=agg.root if agg.root.exists()
                            else agg.root.parent, capture_output=True, text=True).stdout.strip()
    if inside and Path(inside).resolve() != agg.root and (Path(inside) / "kb").exists():
        sys.exit(f"{agg.root} is inside the bundle repo {inside}; put the aggregate somewhere else")
    return {"add": cmd_add, "sync": cmd_sync, "remove": cmd_remove, "list": cmd_list}[a.cmd](agg, a)


if __name__ == "__main__":
    sys.exit(main())
