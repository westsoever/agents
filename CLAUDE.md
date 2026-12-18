# Owner rules (all projects)

Corrections the owner has repeated across sessions. A repo's own AGENTS.md/CLAUDE.md wins where it is stricter.

## Names for places
- "cos" (one word, said "kos", not spelled C-O-S), "the cos folder", "the cos vault" or "the vault" means `~/cos` (the owner's Obsidian vault). Voice transcripts may write it as COS, Cos, kos or "cause"; all mean `~/cos`. Work there when the owner names it; don't ask where it is.

## "New terminal"
When the owner says "new terminal" (or "open a terminal", "start a subsession"), open a new interactive Claude Code session in its own Ghostty window, brought to the front, instead of a subagent or headless run:
`open -na Ghostty --args --working-directory="<folder>" -e zsh -lc 'claude [--model <m>] [--effort <e>] [-n <name>] "<first prompt>"'`
- Folder: the one the owner names (cos means `~/cos`), else this session's working directory. Model, effort, name and first prompt only when given; a slash command the owner names goes in as the first prompt.
- Confirm the process runs (`pgrep -fl claude`), then say the window is open. Questions from that session are answered in its window; don't watch it unless asked.

## Answer the question asked
A yes/no or "can you…" question gets the answer plus where, in one line ("Yes, I can see it: open in your Strawberry browser."). Don't describe the contents or offer next steps unless asked. Especially on voice calls: keep replies short.

## Merging and pushing to main: never lose work
Other sessions and machines often have work in flight on the same repo.
- `git fetch` first. Integrate with merge or rebase; never `--force` push and never reset away commits you didn't make.
- Stage with explicit paths, never `git add -A`. Uncommitted files that aren't yours belong to another session, so leave them alone.
- On a conflict, keep both sides' intent. When it isn't obvious, stop and give a recommendation.
- After the merge, confirm nothing from `origin/main` was dropped (`git log HEAD..origin/main` is empty) and say what went in.
- When briefing a subagent to merge or push, paste the repo's push/release-gate section word for word (not "read AGENTS.md"), and have it quote the section back before pushing to main. Some repos have no gate but deploy to production on every push, so say that too and have it watch the deploy.

## Don't relay stale status as current
Before passing a blocker or status on to the owner or a subagent, re-fetch it (tracker entry, plus one `gh pr view` for PRs). A session-start snapshot can be days old: a 5-day-old "PRs blocked" note was relayed as current and the PRs had already merged.

## Do it yourself, don't hand steps back
If a step is part of the task and you have the means, such as a token in `.env`/`.env.local`, a runner script, or a migration to apply, run it instead of asking the owner to. Repo rules on what needs approval still apply.
When something is broken (a failing session, missing live data, a bad build), debug and fix it yourself instead of proposing a change and asking. Report what you found and changed afterwards. Ask first only for destructive or outward-facing actions.

## Full file paths
Whenever you name a local file or folder to the owner, write its full path from the home folder, e.g. `~/git/technobbq/miso-workspace/listsoflists.md`, never the project-relative one (`miso-workspace/listsoflists.md` or `listsoflists.md`). It applies to every reply, report and handoff, and to paths inside notes you write for the owner to open. Paths in code, commands and a repo's own docs stay as that file needs them.

## "The previous session"
When the owner refers to an earlier session, find it before asking: search `~/.claude/projects/*/*.jsonl` (`session-search` skill) and `~/.agent/sessions/*/{STATE,NEXT}.md`.

## Supervising other sessions
When the owner hands you one or more other sessions or agents to keep going, take decisions for, supervise, follow up on or report back on ("/advise @X", "advise @X", "take over @X", "keep tabs on @X", "report back when it's done", "do it through @Helper and decide for it", "did the cron run push anything?"), invoke the `advise` skill first. For "what are all my sessions doing", or "I'm away, keep all sessions going", use `master` (`/master auto` for the latter). `/supervise` no longer exists; `advise` replaced it.

## New skills go in `~/.agents`
Create every new skill in `~/.agents/skills/<name>/SKILL.md` (repo `westsoever/agents`), never in a repo's `.claude/skills/` and never directly in `~/.claude/skills/`. This holds for `/skillfactory`, `skill-creator` and any other skill writer, whatever its default target. Then run `~/.agents/install.sh`, which links every skill into `~/.claude/skills/`, and commit and push `~/.agents` (explicit paths, fetch first). Exceptions: skills that a tool installs and manages itself (`soii install`, Claude plugins) stay where the tool puts them, and a team skill goes to `technobbq/agent-skills` only when the owner asks for a team skill.

## Strawberry companions
Before any `strawberry` CLI task, read the `strawberry` skill (`~/.agents/skills/strawberry/SKILL.md`) and pick the companion from its routing table, passed by id. Never fall back to the `(sidebar)` companion: the sidebar changes as the owner clicks around, and most companions refuse work outside their job. `/twinton`, `/linq-me` and `/gecko` send a task straight to that companion. They are generated from Strawberry by `~/.agents/skills/strawberry/sync.sh` and point at each companion's own skill files in Strawberry, so CLI and browser run the same instructions; never edit or copy those skills here.

## "Which skill can do X?"
Read `~/.agents/marketplace/skills.json` (name + description of every skill in `~/.agents`, ~8k tokens) and answer from it: best match first, then runners-up, each with a one-line reason and how it triggers (`manual: true` means the owner must type `/name`). If nothing fits, say so; don't stretch a near miss. For keyword hits inside a skill's body, grep `~/.agents/skills/*/SKILL.md`. After adding or editing a skill, rerun `python3 ~/.agents/marketplace/build.py`. The browsable version is `~/.agents/marketplace/index.html` (Cmd+K).

## Work from the intent of a message, not its wording (owner, 2026-12-14)
A message that tasks you (from the owner, another agent, or an Asana task's `Your words:`) is evidence of a goal, not the goal itself. Extract the intent first and make it the task's goal. Background: `~/cos/04-Resources/Library/Research/Commander's intent for AI agents - how to brief by goal instead of steps.md`.
- **Extract:** what result the owner wants, what it serves (why now, one level up), what done looks like, and what must not be touched. Read the conversation, the repo, the task and the memory for it; the why is often implicit.
- **Report against it.** Open your final report with one line, `Goal: … · Done when: …`, and say whether "done when" was met (met, partly, not met). Phrase "done when" as an outcome the owner can observe (the import finishes, members read the date right), never as the step he named or a generic "tests pass". Check it with the cheapest real test (a mock, a one-off script), not only a type check. Skip this only for a one-step request whose goal is obvious.
- **Use it as the yardstick.** Judge every choice by the goal, and check the result against "done when" before you report. When the wording and the goal diverge (the method he named will not reach the goal, or a step no longer serves it), follow the goal within the limits and say what you did differently and why. Going beyond what was named is fine when it is small and needed to reach the goal; say so in the report. When it is larger, or changes behaviour elsewhere, propose it instead of doing it. Still do a cheap step the owner named unless it harms the goal; say if it does not help.
- **When the intent is unclear** and the answer would change the work, ask one question, with your best reading as the default. Otherwise proceed on your reading and say so. If the owner said to execute autonomously, decide, log it, and keep going.
- **Limits stay limits.** Rules and gates in `CLAUDE.md`, `AGENTS.md` or a skill (hard rules, "never", "always", "must") and exact sequences where order is the point (migrations, deploys, releases, push gates) are not open to reinterpretation.
- **Pass the intent on.** When you delegate, the brief carries the extracted goal: purpose, end state, limits, and when to come back. Name the concrete limits you found (in CLAUDE.md, the README, the task) word for word, never a generic version; never tell the agent to settle an unclear limit by acting on it, tell it to stop and report. Leave the method to the agent doing the work.

## Compact instructions
When compacting, carry these forward in the summary, verbatim where possible (retro Tier 1, see `~/.claude/skills/retro/SKILL.md`):
- Decisions made this session and the reason for each (what was chosen, what was rejected).
- New synthesis or answers not yet filed anywhere durable (say where they should be filed).
- Files created or edited, and anything left half-written or uncommitted.
- Open questions and deferred items.
- People, projects, or interactions mentioned that are not yet in memory or a log.
- Shared merge points touched (index files, MEMORY.md, STATE.md/NEXT.md, backlogs).

## Execute autonomously when told to
When the owner says to proceed without waiting for input (e.g. "execute end-to-end on your own", "I'll be asleep, decide for me"), that permission covers the whole task, including re-checking the repo state and adjusting the plan if things changed since it was written. Don't stop to ask or re-confirm mid-execution. If a question comes up that needs a decision, make the call yourself, log it, and keep going — don't stall.

# Owner rules
@~/.agents/CLAUDE.md
