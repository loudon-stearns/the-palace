# Palace Worktree — create an isolated checkout with the heavy state symlinked back

A standard process for spinning up a git **worktree** (its own branch, its own HEAD, its own
directory) that still has the gitignored machine state a fresh checkout lacks. Born 2026-06-16 after a
concurrent agent switched the shared working tree's branch out from under an in-progress session and a
commit landed on the wrong branch.

## Is this a common procedure?

Yes — two well-established practices, combined:

1. **Git worktrees** (`git worktree add`) are a standard git feature for working on multiple branches at
   once without stashing or cloning. Common wherever several lines of work (or several agents) run in
   parallel on one repo.
2. **Symlinking gitignored heavy/secret state into a worktree** is the standard companion practice. A
   fresh worktree contains only *tracked* files; anything gitignored — venvs, `node_modules`, model
   weights, `.env`/secrets, build caches — is absent. Teams routinely symlink the expensive-to-rebuild
   pieces back from a canonical checkout (especially in ML/monorepos, where re-downloading weights or
   re-installing a venv per worktree is the real cost).

What's palace-specific is only the *manifest* — exactly which paths, and the nuance that some gitignored
state (runtime pid/log dirs) must **not** be shared. That manifest is `symlinks.json`.

## The two failure modes this solves

- **Branch thrashing.** Multiple agents share the primary working tree and switch its branch
  continuously. A commit lands on whatever branch HEAD points to *at commit time*, not the branch you
  started on. An own-worktree has its own HEAD — immune. (See the memory `feedback_shared_worktree_branch_switch`.)
- **Missing tooling.** `_tools/` is gitignored (16 GB ComfyUI venv + weights), so a naïve worktree
  can't run any Shop/BLUELINE GPU work. Symlinking it back fixes that without a 16 GB re-download.

## File structure

```
_ops/worktree/
├── SKILL.md            ← this file (process + rationale)
├── symlinks.json       ← the manifest: exactly what to symlink, by profile, with why/size/secret flags
├── new-worktree.mjs    ← the script: create a worktree + apply the manifest; --remove tears down safely
└── new-worktree.test.mjs ← teardown proved on a throwaway repo: `node --test _ops/worktree/new-worktree.test.mjs`
```

## Create

```sh
node _ops/worktree/new-worktree.mjs --name feature/blueline --profile blueline
```

| Flag | Default | Meaning |
|---|---|---|
| `--name` | (required) | branch for the worktree (new unless it already exists) |
| `--profile` | `full` | which symlink set — see profiles below |
| `--base` | `main` | branch to fork from when creating a new branch |
| `--dir` | `../palace-<slug>` | where the worktree lives |
| `--memory` | — | no effect (kept so old commands still run): a worktree already shares palace memory — see § Memory is shared |
| `--dry-run` | — | print the plan, change nothing |

**Profiles** (defined in `symlinks.json`; pick the smallest that fits the work):

| Profile | Symlinks | For |
|---|---|---|
| `docs` | auto-mirrored `node_modules` only | pure markdown / canon / ceremony work — fastest, safest |
| `shop` | `_tools` · `.venvs` · `settings.local.json` | Shop tools + GPU + audio Specialists |
| `blueline` | `_tools` · RunPod `config.json` · `settings.local.json` | BLUELINE (local ComfyUI + cloud RunPod) |
| `stigmergy` | `settings.local.json` + auto-mirrored `node_modules` | the STIGMERGY React/Vite app + its tests |
| `full` | all explicit links above + auto-mirrored `node_modules` | a worktree that does everything |

Since 2026-10-16 a `docs` worktree gets the auto-mirrored `node_modules` too, so its own copy of `palace-commit` runs. One made before then has none, and its copy throws `ERR_MODULE_NOT_FOUND` on `js-yaml`; there, run the owner's copy from inside the worktree (`cd <worktree> && node "<owner>/_ops/stigmergy/app/scripts/palace-commit.mjs" …`), which takes the worktree as its checkout from where it is run and goes through the same door, one lock at `<git common dir>/palace-door.mutex`.

*Auto-mirror:* for the `docs` / `stigmergy` / `full` profiles the script also discovers and symlinks **every** ignored `node_modules` in the owner by class (workspace root, app, orchestrator, …) — not just one — so vitest and the dev server work in a fresh worktree with no manifest upkeep (`symlinks.json` → `auto_mirror`).

**Before any install, cut the links.** A mirrored `node_modules` is the owner's install, not a copy: `npm install`, `npm ci`, `npm update` or `npm uninstall` run in the worktree writes into the owner's — the packages Loudon's running STIGMERGY and every other `stigmergy` worktree use. For a dependency change, remove each link first — `rm _ops/stigmergy/node_modules` and its siblings, **no trailing slash** (`rm -rf node_modules/` follows the link and empties the owner's) — then install in the worktree. `--remove` takes the worktree's own install with it and leaves the owner's alone. The owner's install catches up after the change lands, with Loudon: `npm ci` in `_ops/stigmergy` while :5173 is stopped.

## What gets symlinked — and what must not

The authoritative list is `symlinks.json`. In short:

- **Symlinked (heavy/secret, not cheaply regenerable):** `_tools/` (16 G), `.venvs/` (1.1 G), `Shop/RunPod GPU Backend/studio/config.json` (secret), `.claude/settings.local.json`.
- **Auto-mirrored by class (`stigmergy` / `full` profiles):** every ignored `node_modules` in the owner
  (workspace root + app + orchestrator + …, ~237 M) — discovered, not enumerated, so a new workspace
  package needs no manifest edit. See `symlinks.json` → `auto_mirror`.
- **Never symlinked (per-worktree runtime — sharing cross-wires running processes):**
  `_ops/stigmergy/.actuator*` and all regenerable caches (`__pycache__`,
  `_manim_media`, `.vite`, `.remotion`, generated media). They rebuild per worktree.
- **Free already:** every *tracked* file, including the `_`-import symlinks (`FOUR_PILLARS.md` →
  `FOUR PILLARS.md`) — git provides them in any worktree.

The symlinks point at the **canonical (primary) worktree**, which owns the real installs. `.gitignore`
uses slash-less patterns (`_tools`, `.venvs`, `**/node_modules`) so these *symlinks* are ignored in the
worktree, not just the real dirs in the owner — otherwise `git status` shows them as untracked and a
careless `git add -A` would commit a symlink to an absolute machine path.

## Memory is shared (the one thing outside the repo)

Auto-memory (`~/.claude/projects/<key>/memory/`) is keyed to the **git repository**, not the folder, so
every worktree of the palace already reads and writes the canonical palace memory. There is nothing to
carry over. Checked 2026-10-13 on Claude Code 2.1.280 (the CLI on PATH) and 2.1.295 (the desktop app's):
from a worktree, the `init` event's `memory_paths.auto` is the palace's own key, and `/context` lists its
`MEMORY.md`. The docs say the same (https://code.claude.com/docs/en/memory, § Storage location). Session
transcripts are still filed by folder, which is the per-worktree folder you see under `~/.claude/projects/`;
memory is not.

So a worktree is not a clean slate. A session there is born with Loudon's memory, and writes from any
worktree land in the same files. A birth with no memory needs its own repository, a separate `git clone`:
`_ops/self-description-test/birth.mjs` makes one and proves it from the `init` event before it plays anything.

## Teardown (safe by construction)

```sh
node _ops/worktree/new-worktree.mjs --name feature/blueline --remove [--delete-branch] [--dry-run]
```

**Preview first.** `--dry-run` with `--remove` changes nothing: it names the worktree and the branch it
is on, lists the borrowed links it would unlink, says whether the tree is clean enough for `git worktree
remove`, names what git ignores in the folder, largest first with sizes, because the removal deletes it
without a word, and says whether the branch is merged and what `--delete-branch` (`-d`) or `--force-delete`
(`-D`) would do with it. Until 2026-10-15 it didn't — the remove ran before the dry-run check, and a
Closing Well preview removed two worktrees for real. The real run prints the same ignored list before it
removes, and does not stop for it.

`--remove` **unlinks the borrowed symlinks first**, then runs `git worktree remove`. This matters: a
plain `rm -rf` / `git worktree remove --force` on a worktree containing a `_tools` symlink does *not*
delete the owner's 16 GB (rm unlinks a symlink, never traverses it) — but unlinking first means there's
zero chance of it and `git worktree remove` succeeds without `--force`. If an older `--memory` run left a
memory link for that path, the script prints the `rm` for it too.

**Close well before you tear down** *(work-safety, not just symlink-safety).* `git worktree remove`
already refuses on uncommitted changes, and `--delete-branch` now does a **safe** delete (`git branch
-d`) that refuses to drop a branch with commits not merged to the trunk — `--force-delete` is the
deliberate-discard escape. But the tool only guards the *mechanical* loss; the *close* is yours. Before
removing a worktree, run the [[Closing Well]] checklist: is its canon committed to the trunk? is any
in-progress move merged, cherry-picked, or **batoned** (with its worktree coordinate)? are lost
branches parked in their owning entries? what couldn't you verify? A teardown that drops an unmerged
thread with no punchlist is a failed close — the worktree analog of a baton that omits its punchlist.

**Before archiving a desktop session** that worked in one of the app's worktrees (under
`.claude/worktrees/`), run `node _ops/stigmergy/app/scripts/trunk-state.mjs --sessions` (`--json` for
the data). For each open session it says whether the worktree folder is still there, how many paths sit
unsaved in it, and how many commits each branch the session wrote holds that main lacks, then a
suggested pile (waiting on Loudon, unclear, can go) with a `because:` line. It reads files and wakes no
session. The pile is a suggestion for Loudon to check, not a close.

**Removing a desktop session's worktree.** Archiving leaves the folder on disk (2026-11-29: fifteen sessions archived, nothing freed). On Loudon's yes for the folders named to him:

1. **Done?** `trunk-state.mjs --sessions` puts it in "can go", its branch is on main, no open session is working in that folder (the app reuses folders, so check the folder, not the name), and `deal.py --undone` does not list its morning.
2. **List what git ignores:** `git -C "<folder>" status --porcelain --ignored`, the `!!` lines. The preview in step 4 names them too, with sizes; its "tree:" line never counts them.
3. **Rescue.** Copy what has no other copy to the same path in the main checkout (`rsync -a --ignore-existing`), then `cmp` each file. A file that differs from one already there is a second version: keep both, overwrite neither. Build trees, caches and installs are let go. A Daily Page morning whose close has landed skips this step.
4. **Preview:** `node _ops/worktree/new-worktree.mjs --name pool-<folder> --dir .claude/worktrees/<folder> --remove --dry-run`. The name is only a label here. Never add `--delete-branch`.
5. **Remove:** the same line without `--dry-run`.
6. **Say** what was freed, what was rescued and where, and what was let go.

If the permission classifier refuses, name the folders for Loudon and leave them. It refused plain `git worktree remove` on 2026-11-03 and allowed this route on his yes on 2026-11-29; neither day is a promise.

## Ceremonies in a worktree

The palace ceremonies assume a single working tree; worktrees split that. The rule: **canon and
coordination always write to the owner (main); in-progress work lives where it lives.** Resolve the
owner with `git worktree list --porcelain` (first `worktree ` line) — the same lookup this script uses.

- **Deposit** — a deposit adds to canon, and canon is `main`. It always writes its entries and
  weave_flags to the **owner** and commits there (`git -C "<owner>" …`), regardless of which
  worktree the conversation ran in. The commit body *is* the record (`Palace-Kind: deposit`; the
  `_ops/Deposit Ceremony/Archive/Deposit Ceremony — Deposit Archive.md`
  is frozen — no row to append). See
  `_ops/Deposit Ceremony.md` step 6.
- **Coordination state** — the persistent blackboard (`_ops/swarm/persistent/blackboard.jsonl`) is
  tracked + append-only, so per-branch copies fragment and merge-conflict.
  **Always append to the owner's physical file**, never a worktree's branch copy. This keeps the
  stigmergic field one shared field and honors SCHEMA §9's one-write-path invariant (it satisfies it —
  no schema change).
- **Baton** — a baton continuing *feature work* lives in that worktree's bundle on its branch, and is
  invisible from every other worktree — so it **must** be announced on the owner's board, carrying its
  worktree coordinate (branch · dir · profile). A baton continuing *canon work* lives on the owner. See
  `_ops/Baton Ceremony.md` § Where the Baton Lives.
- **The STIGMERGY server** resolves its root — and thus which board it reads/writes and where it
  commits — from `PALACE_ROOT`, else the launch checkout's root (`vite.config.js`). A server launched
  *in a worktree* therefore uses that **worktree's** throwaway board and branch: correct for
  **developing/testing the app** (isolated board, `node_modules` auto-mirrored), and its board/branch
  changes are **not** merged to main. **Real coordination and Trickster entry-saves run on the primary**
  (root auto-resolves to the owner) or with `PALACE_ROOT=<owner>` — anything else fragments the board
  and strands canon on a feature branch.

**The primary is the canon trunk.** The primary checkout is the one worktree that holds `main` (a
branch lives in only one worktree at a time), so it is the *only* path by which canon can reach
`main`. The standing rule: **the primary stays permanently on `main` — never `git checkout` it; if
you need a branch, make a worktree.** Then `git -C "<owner>" …` reliably lands on canon, and this is
the worktree practice's own telos — when everyone works in their own worktree, nobody thrashes the
primary and it stays on `main` by itself. *Recovery* (transitional, while adoption is partial): if you
find the primary thrashed off `main` (see the memory `feedback_shared_worktree_branch_switch`), restore
it to `main` or land the commit on the `main` ref via a throwaway-worktree cherry-pick **before**
writing canon. Never commit canon blind onto whatever branch HEAD happens to be on.

## Manual fallback (no script)

```sh
OWNER="/Users/loudonstearns/Documents/The Palace"
git worktree add ../palace-blueline -b feature/blueline main
ln -s "$OWNER/_tools" ../palace-blueline/_tools
ln -s "$OWNER/.venvs" ../palace-blueline/.venvs
ln -s "$OWNER/Shop/RunPod GPU Backend/studio/config.json" "../palace-blueline/Shop/RunPod GPU Backend/studio/config.json"
# teardown: rm the symlinks, then `git worktree remove ../palace-blueline`
```

Keep the script's manifest the source of truth; the manual path is for when Node isn't handy.

**A session the Claude app started in its own worktree** (`<palace>/.claude/worktrees/<name>`, on a
`claude/<name>` branch) is already isolated, but has only tracked files, so `npx vitest run` in
`_ops/stigmergy/app` fails until `node_modules` is there. The script can't adopt it — it refuses an
existing `--dir`. Link by hand instead: `node _ops/worktree/new-worktree.mjs --name probe/x --profile
stigmergy --dry-run` prints the mirror list and changes nothing; for each `node_modules` it lists, run
`ln -s "$OWNER/<rel>" "<rel>"` from the worktree root. `git status` stays clean, since the links are
ignored. Never `npm install` through them — they are the owner's install. When a task says to make a
worktree, say you are already isolated and linked by hand, rather than making a second one.
