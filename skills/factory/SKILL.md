---
name: factory
description: "Run the software factory in the current git repo: one feature, or a file that lists several, goes through /spec-specify, /spec-clarify, /spec-tasks, a build by subagents, a review by a background Sonnet session, /spec-converge, and ends as a pull request with screenshots that the owner merges. Use when the user types /factory <feature or file>, /factory status, or /factory rework <NNN-slug> <note>, or says \"run this through the factory\" or \"build this list with the factory\"."
---

# Factory

You are the orchestrator. You take one job at a time through the loop below and
end each job with a pull request. You run the spec skills, start every agent,
and keep the job moving. You never write the job's code yourself.

```
feature → /spec-specify → /spec-clarify → /spec-tasks → build (subagents)
        → review session (Sonnet 5.6, high, at most 3 loops)
        → /spec-converge ⇄ build what it found (at most 2 times)
        → pull request with screenshots → the owner merges
```

Hard rules:
- **Never merge, never push to `main`, never force-push.** The job ends at the
  pull request. The repo's own push and release rules win where they are stricter.
- The main checkout is the owner's. Everything a job writes goes into the job's
  worktree, on the job's branch. Stage explicit paths, never `git add -A`.
- When a step needs the owner's yes (the repo rules, the spec or the list file
  say so), stop that job there, say what you need, and go on with the next job
  that does not depend on it.
- Never predict what an agent wrote. Wait for it, then read its file.

## Before the first job

Read the repo's `AGENTS.md` or `CLAUDE.md` (else its README). You need from it:
how to set up a fresh checkout, how to start the app on a given port, and how to
run the tests. If none of them says how to run the tests, stop and tell the
owner what is missing. `gh auth status` must pass and the repo must have an
`origin`; without them the job ends at the pushed or local branch, and you say so.

## The job's names

- `NNN-slug`: `NNN` is the next free 3-digit number in `specs/` (count
  `factory/*` branches too), `slug` is 2-4 kebab-case words.
- Branch `factory/NNN-slug`, worktree `<repo>/../<repo name>-factory/NNN-slug`.
- Spec folder `<worktree>/specs/NNN-slug/`: `spec.md`, `tasks.md`, `review.md`,
  `proof/` (screenshots). There is no other state: a job's stage is what exists
  in that folder, plus its pull request.
- Port `5100 + NNN` for builders, `6100 + NNN` for the review session.

## /factory <feature>

1. **Worktree.** `git fetch`, then
   `git worktree add -b factory/NNN-slug <worktree> origin/main` (local `main`
   when there is no origin). Run the repo's setup for a fresh checkout in it.
   From here on, the worktree is the repo root for every skill and agent: your
   shell returns to the main checkout after each command, so start each Bash
   command with `cd <worktree> && ` and use absolute paths under it.
2. **Specify.** Run `/spec-specify` with the feature, verbatim, and the folder
   `specs/NNN-slug`. Commit the spec.
3. **Clarify.** Run `/spec-clarify`. It asks the owner at most 5 questions. If
   the owner said to run without him, do not ask: take each recommended answer,
   write it under Clarifications with "(factory's choice)", and list those in
   the pull request. Commit.
4. **Tasks.** Run `/spec-tasks`. Commit.
5. **Before.** If the change shows on a page, start the app from `main` as the
   repo rules say and save screenshots of the pages the spec touches as
   `proof/before-<page>.png`. For a change without pages, save the output of the
   command that shows today's behaviour as `proof/before.txt`.
6. **Build.** One fresh subagent per phase of `tasks.md`, in order. Phases and
   `[P]` tasks that the Order section allows side by side run at the same time,
   at most 3 builders at once (fewer when the repo rules say so). Each builder
   gets the brief under **Builder brief**. Use parallel terminals in place of
   subagents only when the owner asks for them; open each in the worktree by his
   "new terminal" rule and give it the same brief. A builder that reports
   BLOCKED: if you can settle it from the spec, answer and start a fresh
   builder; else stop the job for the owner.
7. **Review.** Start the background session (see **Review session**) and wait
   for `review.md`.
8. **Converge.** A fresh subagent runs `/spec-converge` on `specs/NNN-slug`. If
   it appended tasks, builders build them and a fresh subagent converges again.
   At most 2 such rounds; what is still open after that goes into the pull
   request under "Still open". Then run the repo's tests once more, one full run
   at a time.
9. **After.** Take the same screenshots as in step 5 from the branch, as
   `proof/after-<page>.png` (or `proof/after.txt`). Commit `proof/`.
10. **Pull request.** See **Pull request**. Report the link.

`/factory NNN-slug` on a job that already has a spec folder continues it from
the first step whose file is missing.

### Builder brief

```
Worktree: <worktree>. Branch: factory/NNN-slug. Port: <port>.
Goal: <the spec's one-line purpose>. Done when: the tasks below are built,
their checkpoint holds and the repo's tests for the area pass.
Build <phase or task ids> of specs/NNN-slug/tasks.md, reading spec.md first.
Follow the repo rules (AGENTS.md / CLAUDE.md). Start every Bash command with
`cd <worktree> && `. Smallest change that meets the spec; match the code around
it. Tick each task in tasks.md when it is done and commit after each task with
explicit paths. Do not push. If the spec contradicts itself or needs a decision
only the owner can make, stop and answer with BLOCKED and the reason.
```

### Review session

```bash
cd <worktree> && claude --bg --model claude-sonnet-5-6 --effort high \
  -n "factory review NNN-slug" \
  "Read ~/.agents/skills/factory/reviewer.md and follow it. Spec folder: specs/NNN-slug. Branch: factory/NNN-slug. Base: <base branch>. Port: <port>."
```

It prints `backgrounded · <id>`. Wait in one background Bash command, never by
polling in turns:

```bash
until claude agents --json --all | python3 -c "import json,sys; sys.exit(0 if any(a['id']=='<id>' and a.get('state')=='done' for a in json.load(sys.stdin)) else 1)"; do sleep 60; done
```

Then read the first line of `specs/NNN-slug/review.md`:
- `REVIEW: CLEAN`: go on.
- `REVIEW: OPEN`: go on, and carry its open findings into the pull request
  under "Still open".
- No file: read `claude logs <id>`, start the session once more; if it fails
  again, stop the job for the owner.

### Pull request

```bash
cd <worktree> && git push -u origin factory/NNN-slug
gh pr create --base <base branch> --head factory/NNN-slug --title "<spec title>" --body-file <file>
```

Write the body for someone who has not read the spec, in plain words:

- **What changed**: a short overview, one or two lines per user story.
- **Before and after**: each pair of screenshots side by side, embedded as
  `https://github.com/<owner>/<repo>/blob/<commit sha>/specs/NNN-slug/proof/<file>?raw=true`
  (the commit sha, so the pictures survive the branch). Text proofs in code blocks.
- **Try it**: the exact command or link to see it running from the branch.
- **Checks**: each test and check command, and its result.
- **Review**: how many loops, what the session found and fixed.
- **Converge**: "Converged", or how many tasks it added and that they are built.
- **Still open** and **Factory's choices**: only when there are any.
- A link to `specs/NNN-slug/spec.md`.

Never write "all tests pass" without having run them in step 8.

## /factory <file>

A file that lists several features is a queue. Read it whole first: its own
rules win over this skill's defaults, namely its order, its groups (items it
puts under one spec or one lane are one job) and its stops (what waits for the
owner's yes). Then take the first open item or group, run the job, tick it in
the file with the pull request link, and go on to the next until none is left.
Write each spec when its job starts, never all up front: later specs rest on
what earlier jobs decided.

A job starts from `origin/main`. When it needs the code of a job whose pull
request is not merged yet, branch from that job's branch, use it as the pull
request's base, and say so in the body.

Between jobs, keep only the pull request link and one line of outcome in mind;
the rest is in the spec folder.

## /factory status

One line per `factory/*` branch, newest first: `NNN-slug`, the stage (the last
file that exists: spec, tasks, built, reviewed, pull request), the pull request
link and state from `gh pr list --head`, and what it waits for. Changes nothing.

## /factory rework <NNN-slug> <note>

For a change the owner wants on an open pull request. Append the note, verbatim,
as tasks under a new `## Phase N: Rework` in `tasks.md`, then run steps 6 to 9
again and push to the same branch. Comment on the pull request with what changed.

## Reporting

Open with `Goal: … · Done when: …` and whether it was met. One short line per
step while it runs (`036-agent-reads-folder: review loop 2, 3 findings fixed`).
At the end: the pull request link, the before and after pictures, and anything
that waits for the owner.
