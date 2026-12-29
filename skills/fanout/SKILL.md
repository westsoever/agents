---
name: fanout
description: Use when the owner says "/fanout", "with /fanout", "fan this out", "with subagents", "do it in parallel", or asks to hand a job to subagents. Also when "/subtask" stands inside a sentence ("with /subtask", "run it through /subtask agents"), this skill's old name. Splits the work into independent pieces, runs each in its own subagent (in parallel, in the background), then collects and reports the results. The owner can hand over a whole numbered list or a batch of tasks and walk away.
---

# /fanout

Called `/subtask` until 2026-12-29. Renamed because Claude Code has its own `/subtask`, which starts one background copy of the conversation.

The owner hands you a job and wants it done by subagents, not step by step in this session. Start right away, report when done. Text after `/fanout` (or the sentence it sits in) is the job; "with /fanout" at the end of one item in a list applies to that item only.

## Steps

1. **Split.** Break the job into pieces that don't depend on each other: one per repo, per task id, per list item, per file group. Pieces that need another piece's output run after it, not beside it. A job that is a single small step doesn't need a subagent: do it here and say so.
2. **Brief each subagent** like a peer who has no context. Start from the owner's intent as you extracted it (owner rule "Work from the intent of a message" in `~/.agents/CLAUDE.md`): the piece's purpose in that goal, its end state, its limits word for word, and when to come back. Add the exact paths or ids, what is already ruled out, the repo rules that apply (paste the relevant `AGENTS.md`/`CLAUDE.md` section word for word, not "read AGENTS.md"), and what to return. When briefing a subagent to merge or push, follow the owner's global push/merge rule (fetch first, explicit paths, never force-push, confirm nothing from `origin/main` was dropped).
3. **Launch in parallel.** Send all independent subagents in one message with `run_in_background: true`. Use `isolation: "worktree"` when two of them could edit the same repo. Model: the session default, or the one the owner names ("on Opus" means `model: "opus"`). Pick a read-only type (`Explore`, `data-checker`) for checks and counts; `general-purpose` for work that edits.
4. **Keep working or wait.** Do other parts of the owner's message meanwhile. Don't poll: you are notified when a subagent finishes. Never write a result for a subagent that hasn't reported.
5. **Verify.** Read what each subagent says it did against the repo or the tool's real state (a `git log`, a row count, a file listing) before you repeat it. Say plainly when one failed or skipped something.
6. **Report.** One short summary: what each subagent did, what changed, what needs the owner. If the owner said "take all decisions for me", decide, log the decision, and keep going. If they asked for errors in a file ("write them in an error file"), write that file.

## Owner conventions

- Tasks in Asana (`~/cos`, Hotlist): the calling skill's rules decide who writes to Asana; `/open` keeps all Asana writes in the main session; without a calling skill, the main session writes per `AGENTS.md`. Subagents commit per task and don't push unless asked. Don't create new tasks when told not to.
- **Don't send personal data** (the owner's email address, tokens) to external APIs from a subagent unless the brief says to.
- Commit and push stay the owner's call: `/fanout` runs the work, `/commit` and `/merge` land it.
