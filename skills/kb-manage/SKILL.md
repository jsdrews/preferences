---
name: kb-manage
description: Build and maintain a knowledge aggregate — one OKF bundle assembled from the kb/ bundles of other git repos — by adding repos by URL, syncing them, removing them, and validating the result. Use for "add this repo's kb", "sync the kb", "update the aggregate", "what's in the aggregate". Not for changing a bundle's contents (that happens in its own repo).
---

# kb-manage

The tool is `scripts/aggregate.py`, run through the Taskfile of the repo that
ships it (the same repo as this skill). `AGG` is the
aggregate's directory and defaults to `$KB_AGGREGATE`.

| Need | Run from that repo |
|---|---|
| Add a bundle | `task agg:add AGG=<dir> -- <git-url or local path>… [--name N] [--ref R] [--path P]` |
| Pull updates from every repo | `task agg:sync AGG=<dir>` (or `-- <name>…` for some) |
| Remove a bundle | `task agg:remove AGG=<dir> -- <name>` |
| See what's in it | `task agg:list AGG=<dir>` |
| Validate it | `task agg:check AGG=<dir>` |

What the tool does:

- **add** sparse-clones the repo into `<dir>/.sources/<name>` (only the bundle
  directory: `kb/`, or else the shallowest `index.md` with `okf_version`). It copies
  the bundle to `<dir>/<name>/`, moving its root frontmatter into `bundle.md` and
  prefixing its `/` links with `/<name>`. Then it records the bundle in
  `bundles.yaml`, regenerates `index.md` and logs it.
- **Local paths:** a local git repo is cloned like a remote, so the aggregate
  gets its *committed* state (uncommitted edits are left out) and links to its
  `origin` on GitHub when it has one. A plain directory is copied as it stands,
  and sync re-copies it, tracking a content fingerprint instead of a commit.
- **sync** fetches each clone, rebuilds copies whose commit moved, and logs the
  commit range plus the concepts added, changed and removed. Nothing is logged
  when nothing moved.
- `index.md` and `log.md` are generated. Never edit them, or anything under
  `<name>/`. To pin a bundle, change its `ref` in `bundles.yaml` and sync.

Before acting, say which aggregate and which repos. Adding a repo you weren't
given, or removing one, needs the user's go-ahead. After any change, run
`task agg:check`.
