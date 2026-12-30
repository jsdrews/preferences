# preferences

My coding preferences as an [OKF](https://okf.md) knowledge bundle, for people
and coding agents. The bundle is in [`kb/`](kb/index.md); start at its root
index. The interactive graph view is published to GitHub Pages.

Preferences are split into `practices/` (how I work, anywhere), `stack/` (what
I build with) and `infra/` (where my own projects run). Other preference
bundles (a team's, a project's) can be layered over this one topic by topic;
the rules are in [`kb/index.md`](kb/index.md).

## Maintaining it

Needs [Task](https://taskfile.dev) and [uv](https://docs.astral.sh/uv/).

| Task | Does |
|---|---|
| `task kb:new -- stack/foo --title 'Foo' --topic foo` | Scaffold a concept |
| `task kb:update` | After editing: mark edited concepts unverified, rebuild indexes, check, validate, rebuild the view |
| `task kb:verify -- practices/foo.md` | Mark concepts reviewed by me |
| `task kb:log -- '**Added**: …'` | Record the change in `kb/log.md` |
| `task kb:viz` | Build the graph view into `site/index.html` |
| `task kb:ci` | What CI runs |

A change goes: edit or `kb:new` → `task kb:update` → review → `task kb:verify`
→ `task kb:log` → commit.

## Skills

For agents working on this bundle:

- [`prefs-interview`](skills/prefs-interview/SKILL.md): add or update preferences by interviewing me.
- [`prefs-maintain`](skills/prefs-maintain/SKILL.md): make a dictated change and keep the bundle valid.
- [`prefs-use`](skills/prefs-use/SKILL.md): use this bundle, and only it, when planning or writing code.

`task skills:link` links every skill in `skills/` into `~/.agents/skills`
(where pi and other Agent Skills tools look; `SKILLS_DIR=…` for elsewhere), so
a `git pull` updates them. It leaves alone anything there that isn't a link.

## Aggregates

`scripts/aggregate.py` builds one bundle out of the `kb/` bundles in other
repos, so an agent can be pointed at a single place. It lives here for now.

```bash
export KB_AGGREGATE=~/kb                                 # where the aggregate lives
task agg:add -- https://github.com/jsdrews/preferences  # clone kb/, copy, index, log
task agg:add -- ~/dev/me/repo-a ~/dev/me/repo-b          # local paths, several at once
task agg:sync                                            # pull every repo, update index and log
task agg:check                                           # official OKF validator
```

Skills: [`kb-manage`](skills/kb-manage/SKILL.md) (build and maintain an
aggregate) and [`kb-use`](skills/kb-use/SKILL.md) (point an agent at it, or at some of its
bundles, aggregates and single bundles by path, in any mix:
`/skill:kb-use preferences tuilib`, `/skill:kb-use ~/kb ~/dev/me/foo/kb`).
