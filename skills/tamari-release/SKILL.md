---
name: tamari-release
description: Maintainers only. Cuts a Tamari shell release from the private dev repo tamari-studio/tamaridev to the public repo tamari-studio/tamari, step by step, following tamaridev's docs/releasing.md. Checks main is clean, green and unmoved, flags migrations, picks the version, lands the CHANGELOG through a PR, exports the snapshot with scripts/publish-public.ts (secret and internal-name scan), has the owner push the public commit and tag, and then moves the org twins (technobbq/tamari, which deploys misobbq.vercel.app) to the new pin. Asks for a clear yes before each step that others can see. Use when the owner says "release tamari", "cut a tamari release", "tag a new tamari version", "ship tamari vX.Y.Z", "get this change onto misobbq", or types /tamari-release.
---

# Tamari release

Tamari has two repos. **tamari-studio/tamaridev** (`~/git/tamari-studio/tamaridev`) is private, where work lands on `main` through PRs. **tamari-studio/tamari** (`~/git/tamari-studio/tamari`) is public and gets one snapshot commit per release ("Tamari vX.Y.Z") plus the tag `vX.Y.Z`. Org twins pin `shell: tamari-studio/tamari` and `version: vX.Y.Z` in `.tamari/tamari.yaml`, so a merge to tamaridev `main` reaches nobody. A change reaches an org only after a public tag and a pin bump in that org's repo.

Hard rules:
- **Read `docs/releasing.md` and `AGENTS.md` in tamaridev first.** If they disagree with this skill, the repo wins, so say what differs.
- **Never move or delete a pushed tag, never force-push, never release with red CI.**
- **A migration only adds.** A release with a migration also needs the mirror into technobbq/tamari (step 7) before its pin moves.
- **ASK** (AskUserQuestion, with **Go ahead** and **Stop here**) before each marked step, and show exactly what will happen. A yes to one step doesn't cover the next one.
- Stage with explicit paths, never `git add -A`. Add the commit and PR trailers your environment asks for.

## 0. Where am I

```bash
cd ~/git/tamari-studio/tamaridev
git remote get-url origin            # tamari-studio/tamaridev
git fetch --tags origin
git status -sb                       # clean
test "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" && echo "HEAD == origin/main"
cd ~/git/tamari-studio/tamari
git fetch --tags origin && git status -sb    # clean, on main, == origin/main
```

If tamaridev is on another branch, dirty or ahead, don't switch it, reset it or pull it, because it may be another session's work. Use a detached worktree instead: `git worktree add --detach ../tamaridev-release origin/main`, run `bun install --frozen-lockfile` there, and work from that worktree. If the public checkout is dirty or ahead, stop and say so.

## 1. Main is ready

```bash
gh run list -R tamari-studio/tamaridev -b main -L 3         # Check: success on the HEAD commit
bun run typecheck && bun run test && bun run build
```

Stop on any failure. Ask whether other work is about to land on `main` if the owner hasn't said.

## 2. What would ship

The previous release is the newest tag on the public repo:

```bash
git -C ~/git/tamari-studio/tamari tag -l 'v*' --sort=-v:refname | head -3     # PREV
git log --oneline --grep "Release PREV" -1                                     # the changelog PR merge PREV was cut from
git log --oneline <that merge>..HEAD
git diff --stat <that merge>..HEAD -- supabase/migrations
```

Show the owner in a few lines: PREV, the commits since PREV, and **any new migrations**. If nothing is worth releasing, say so and ask whether to release at all.

## 3. Choose the version

- **Patch** (`v1.1.0` → `v1.1.1`) for fixes and UI changes with no migration and no step for an org.
- **Minor** (`v1.2.0`) when the release adds migrations, new config keys, new hosting variables or anything an org must do.
- **Major** only when the owner asks for it.

Recommend one with a reason, and let the owner decide. Check that the tag is free with `git ls-remote --tags https://github.com/tamari-studio/tamari.git vX.Y.Z`.

## 4. Changelog through a PR  **ASK**

Add a section at the top of `CHANGELOG.md`, above PREV's section:

    ## vX.Y.Z (YYYY-MM-DD)

    What an org notices: one or two plain sentences. Name the migrations (all additive?) and any
    step an org must take, or say "No migrations, no steps for the org."

    - One short bullet per change someone will notice (optional for a one-change patch).

Use no internal names: the publish scan rejects names like technobbq, misobbq and tamaridev, and personal names. Show the draft and let the owner change it. Then:

**ASK:** "Open PR `release/vX.Y.Z` with this CHANGELOG section and merge it when CI passes?" On yes:

```bash
git checkout -b release/vX.Y.Z origin/main
git add CHANGELOG.md && git commit -m "Release vX.Y.Z: changelog"
git push -u origin release/vX.Y.Z
gh pr create -B main -t "Release vX.Y.Z: changelog" -b "<summary + trailer>"
gh pr checks <n> --watch --interval 20      # check and db must pass
gh pr merge <n> --merge
git checkout main && git pull --ff-only     # (in a worktree: git checkout --detach origin/main)
```

If `main` moved under the PR with other commits, show them. They ship too, so the owner decides whether to continue.

## 5. Export the public snapshot

```bash
bun scripts/publish-public.ts --dest ~/git/tamari-studio/tamari --version vX.Y.Z --commit main --dry-run
```

A secret or marker hit is a **hard stop**: fix it in tamaridev through a PR (or use an `allow` line in `public.manifest` if the owner agrees it is meant to be public), then go back to step 1. When the dry run is clean, run it without `--dry-run`. It commits "Tamari vX.Y.Z" and tags `vX.Y.Z` in the public checkout, and **never pushes**. Show the result:

```bash
git -C ~/git/tamari-studio/tamari show --stat --format='%h %s' HEAD
```

Check that the changed files match what step 2 said would ship and nothing else.

## 6. Publish  **ASK** (the owner pushes)

Pushing the tag publishes the release to every org, and a guard hook blocks agents from pushing `v*` tags. So give the owner the command, and don't try another route around the guard:

```
! git -C ~/git/tamari-studio/tamari push origin main vX.Y.Z
```

Then confirm with `git ls-remote --tags https://github.com/tamari-studio/tamari.git vX.Y.Z`. The public repo has no GitHub release pages so far. Offer one (`gh release create vX.Y.Z -R tamari-studio/tamari --title "Tamari vX.Y.Z" --notes-file <the CHANGELOG section> --verify-tag`) only as an **ASK**.

## 7. Move the org twins

Org repos are listed in tamaridev's `docs/org-repos.md`. The main one is **technobbq/tamari** (`~/git/technobbq/miso-workspace`), which deploys **misobbq.vercel.app**. Its `tamari-deploy.yml` builds the shell at the pinned `version:`, deploys a preview on PRs, and **deploys production on every push to `main`**.

1. **Migrations first (only if the release has any).** The hosted schema there is owned by `db/migrations/`, and `supabase:` is empty on purpose. Mirror each new migration as the next number with a rollback in `db/rollback/` and the header `mirrored from tamari-studio/tamari <timestamp>`, in its own PR. **ASK** before applying it with `bun scripts/db-migrate.ts`. Shell code without its migration breaks production.
2. **Pin bump.** In a branch from `origin/main` (leave other sessions' untracked files alone), run `tamari update` if the CLI is installed. Otherwise edit only the `version:` line of `.tamari/tamari.yaml`. Commit `Shell vX.Y.Z: <what it brings>`, push, and open a PR. Wait for the PR's Deploy (preview) run to pass and give the owner the preview URL from the run summary.
3. **ASK:** "Merge PR #n? This deploys vX.Y.Z to production at misobbq.vercel.app." On yes, merge, then watch it: `gh run list -R technobbq/tamari -L 3` until Deploy on `main` succeeds, and check that the run summary says `shell vX.Y.Z`. Then check the site responds, plus the change itself if it is visible without signing in.

For other org twins, give the owner the same pin bump as a one-line next step. Don't push to their repos unasked.

## 8. Report

Write a few lines: the version, the public commit and tag, the changelog PR, which twins moved (PR, Deploy run, live check), and anything left for the owner. Give paths as full `~/...` paths.

## 9. If the release is bad

Fix forward: merge the fix in tamaridev and run this skill again for the next patch. Never move a pushed tag. To get production back fast, open a PR in the twin that sets `version:` back to the previous tag (**ASK** before merging, because it deploys). That's safe only when the bad release added no migration the old shell can't live with. Migrations only add, so this is normally fine.
