---
name: cos-health
description: "Weekly health check for the COS vault (westsoever/cos), the vault's own version of soii-health. Runs soii's checker, fixes the safe mechanical problems (broken frontmatter syntax, enum case, ISO dates, missing type) directly on main, fills the documented properties on notes added or changed since the last run, runs the vault's own checks from .claude/soii-health.local.md, and writes an overview note to 00-Inbox/Updates/. No branch and no pull request: locally it commits in ~/cos on main without switching branches (so other sessions keep working), in the cloud it pushes to main. Runs every Sunday morning as a claude.ai routine; also use it when the owner types /cos-health or asks for a vault health check."
---

# COS vault health

You check the COS vault against what soii understands, fix what is safe, and hand the rest back as a report. The fixes are mechanical, so they go straight to `main` as small commits; the **overview note** in `00-Inbox/Updates/` is where the owner reviews what the run did.

**Never switch branches in `~/cos` and never open a PR** (owner, 2026-12-19). Other sessions work in the same checkout: a branch switch stops `09-agents/cos-sync/sync.sh` (it skips while `~/cos` is not on `main`), makes `/cos-unbox` stop, and lets other sessions commit onto the wrong branch.

This is the COS version of soii's `soii-health` (which stays as soii installs it). It adds the Updates note and has cloud-routine setup built in.

## 1. Find the vault and soii's scripts

Two ways this runs. Work out which, then set `VAULT` and `SOII`.

- **Local, inside `~/cos`:** `VAULT=.` and `SOII=.soii/soii` (the pinned install).
- **Cloud routine** (the vault and `westsoever/agents` are checked out next to each other, no `.soii/soii` because it is git-ignored): the vault is the checkout containing `soii.config.yml`. Get soii's scripts pinned to the version in `.soii/package.json`:

  ```bash
  VER=$(grep -o 'soiisauce#[^"]*' "$VAULT/.soii/package.json" | cut -d'#' -f2)   # e.g. v0.2.7
  git clone --depth 1 --branch "$VER" https://github.com/westsoever/soiisauce /tmp/soii
  (cd /tmp/soii && bun install --frozen-lockfile)
  SOII=/tmp/soii
  ```

  Without Bun: `curl -fsSL https://bun.sh/install | bash && export PATH="$HOME/.bun/bin:$PATH"`. For `soii view list` use `bun "$SOII/bin/soii.ts" view list --vault "$VAULT" --json`.

If you cannot find the vault, stop and say so.

```bash
git -C "$VAULT" status -sb       # locally: must say "## main"; in the cloud it is a fresh clone
git -C "$VAULT" log --oneline -3
```

**Locally**, if `~/cos` is not on `main`, stop and report: that branch belongs to another session; never switch it back yourself. Don't pull either: cos-sync keeps `main` in step. Uncommitted files belong to other sessions: leave them alone, and skip fixing or filling any note that has uncommitted changes (`git status --porcelain -- <path>`); report it instead.

## 2. Run the checker

```bash
bun "$SOII/scripts/check-vault.ts" "$VAULT" --json > /tmp/vault-findings.json
bun "$SOII/scripts/check-vault.ts" "$VAULT"            # readable version, ends with the Missing properties table
```

Read-only. `$SOII/docs/frontmatter.md` is the field reference. Old gaps in the **Missing properties** table are only counted and reported (point to `/soii-setup`); never bulk-fix them. Only notes added or changed since the last run are filled, in step 4b.

## 3. Also look for (report only, every run)

- **Inbox backlog:** notes in `00-Inbox/` older than 14 days by last commit date (`git log -1 --format=%cs -- <file>`; run `git fetch --unshallow` first in the cloud). **Skip `00-Inbox/Updates/`** (these notes are this skill's own output) and `00-Inbox/agent-queue/`.
- **Orphans:** notes with no `type` that nothing links to and that aren't daily notes, briefs or templates. Cap at 20, give the total.
- **Missing properties:** the checker's table, one line per type.
- **Stale people:** if `last_contact` is far past `cadence`. One line each.

## 3b. This vault's own checks (report only)

Read `$VAULT/.claude/soii-health.local.md` and run **every** check it describes. In the weekly routine none may be skipped: the contradictions, stale-project, map and PARA checks, the views check (3c) and the stale-people check (3) all run every time. Say "couldn't run" only for a real blocker (a file missing), never for effort or time (contradictions with `CRITICAL_FACTS.md` and `SOUL.md`, stale projects, inbox older than 7 days, PARA structure, maps, known exceptions). Report only; never edit notes for these. Findings go under **This vault's checks**. A check you cannot run is reported as "couldn't run: <check>, <why>". Never quote the private files (`CRITICAL_FACTS.md`, `SOUL.md`) in the report or the note.

## 3c. Views (report only)

Run `soii view list --json`. Report every entry in `empty` and every pair in `similar` (with overlap). Suggest removing one of each; removing is the owner's call. Leave the section out when both are empty.

## 3d. Random revisit (report only)

Steph Ango's "random revisit": a few notes nobody reread, checked for links they lack. Pick 5 notes at random (`shuf -n 5`, or `python3 -c` with `random.sample` on macOS) from `04-Resources/Library/`, `06-Wiki/concepts/` and `05-Knowledge/` (not `People/`, not Templates) that link to nothing but their map. For each, name up to 3 existing notes it should link to, found by shared title words, tags or `type`, with one short reason each. Report only, under **Random revisit**; never add the links yourself. The owner adds them, or hands the list to the linking work in `/research` and `/cos-unbox`.

## 4. Fix only what is safe

Work on `main` as it is: no branch.

**Fix** (frontmatter only, smallest edit, one note at a time):

| Finding | Fix |
|---|---|
| YAML that doesn't parse because of an obvious syntax slip (unquoted `:` in a title, tab indent, missing closing quote) | Repair the syntax. Keep every key and value. |
| `enum-case`: value differs only in case | Lower-case it to the documented value. |
| Unambiguous date not in `YYYY-MM-DD` (`2026-10-5`, `5 October 2026`) | Rewrite as ISO. Leave `05/10/2026`-style and partial dates (`2023`, `2017-09`) alone. |
| `missing-type` where every other note in the folder has that type | Add the suggested `type:`. |

**Never** (report instead): change body text, rename, move or delete a file; change a value's meaning; touch `soii: hidden` / `publish: false` notes beyond a syntax repair; fix broken links by creating notes or rewriting links; edit `.obsidian/`, `.github/`, `.soii/` or `soii.config.yml`; decode base64 notes.

**Vault exceptions (never report as to-fix):** a book note with `status: reference` is intentional.

## 4b. Fill properties on new and changed notes

Only notes added or changed since the previous run; old notes stay as they are.

1. **SINCE** = date of the previous run's last commit (`git fetch --unshallow` first in the cloud); none found: 7 days ago.

   ```bash
   SINCE=$(git -C "$VAULT" log -1 --format=%cs --grep='^cos-health:' --before="$(date +%F) 00:00")
   ```
2. List the files, leaving out people cards (the contact-card rulebook, `05-Knowledge/Templates/contact-card-rulebook.md`, forbids empty `email`/`phone` keys and guessed values, which the filler would add):

   ```bash
   git -C "$VAULT" -c core.quotepath=off log --since="$SINCE" --diff-filter=AM --name-only --format= -- '*.md' | sort -u | grep -v '^05-Knowledge/People/' > /tmp/health-changed.txt
   ```
3. Dry run, then write, then commit on its own:

   ```bash
   bun "$SOII/scripts/vault-normalise.ts" "$VAULT" --files-from /tmp/health-changed.txt --json > /tmp/health-filled.json
   bun "$SOII/scripts/vault-normalise.ts" "$VAULT" --files-from /tmp/health-changed.txt --write
   ```

   Commit with explicit paths (take them from `/tmp/health-filled.json`), message `cos-health: fill properties on new notes (<date>)`.

Commit the step-4 fixes the same way (explicit paths, one commit) before this one. Never `git add -A`. If `git commit` finds nothing to commit, cos-sync already committed the edit under a `sync:` message; that is fine. Then re-run the checker and confirm errors went down and nothing new appeared.

## 5. Write the Updates note

Always write one note, even when nothing was fixed: `00-Inbox/Updates/cos-health <YYYY-MM-DD>.md` (create the folder if needed). Layout follows the vault rule: the `# Title` goes on the line directly after the closing `---`, no blank line; the `Map:` line comes after it.

```markdown
---
type: digest
created: YYYY-MM-DD
source: cos-health
---
# Vault health YYYY-MM-DD
Map: [[Home]]

**Result:** one line, e.g. "0 errors, 145 warnings · fixed 3 notes · filled 12 notes · 6 things need you".

## Fixed (N notes)
- `path`: what changed (`status: Reading` → `reading`). "Nothing needed fixing" if empty.

## Filled properties (N notes, since YYYY-MM-DD)
- `path`: keys added.

## Needs you
- Short bullets, paths only, no note contents: broken frontmatter, unknown types, broken links, inbox older than 14 days, orphans, **This vault's checks**, views, missing-property counts.

## Random revisit
- `path` → [[Suggested link]]: reason (up to 3 per note, 5 notes).

Checker before: E errors, W warnings · after: E errors, W warnings
```

Paths, key names and short property values only. Do not paste note contents or quote `CRITICAL_FACTS.md` / `SOUL.md`. Commit this note on its own: `cos-health: updates note (<date>)`.

Soii's Inbox workspace lists these notes and `/cos-unbox` leaves `00-Inbox/Updates/` alone: the owner reads them and deletes or archives them when done.

## 6. Land the commits on main

- **Locally:** nothing more. The commits are on `main` in `~/cos`, and cos-sync pushes them within 5 minutes.
- **Cloud:** `git -C "$VAULT" pull --rebase origin main && git -C "$VAULT" push origin HEAD:main`; on a refusal, pull and retry once. Never force. If it still fails, push the commits to a branch `soii/health-<date>` so nothing is lost, and say so in the reply.

## 7. Finish

Reply with the commits (short hashes, or the fallback branch) and the before/after checker counts. Nothing else.

## The weekly routine

Runs on claude.ai as the scheduled task **cos-health (weekly)**, every Sunday 08:00 Europe/Copenhagen (`CRON_TZ=Europe/Copenhagen 0 8 * * 0`), with `westsoever/cos` (the vault) and `westsoever/agents` (this skill) as sources. It needs GitHub access to `westsoever/cos` to push to `main`. It replaced the older `soii health (cos)` routine, which ran soii's generic skill. Manage it at https://claude.ai/code/routines; debug a run with the `/schedule` skill (`list_runs`, `get_run_log`).
