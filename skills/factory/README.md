# factory

Global `/factory` skill (rewritten 2026-12-29). One feature, or a file that
lists several, goes through `/spec-specify`, `/spec-clarify`, `/spec-tasks`, a
build by subagents, a review by a background Sonnet 5.6 session at high effort
(at most 3 loops, brief in `reviewer.md`), `/spec-converge`, and ends as a pull
request with before and after screenshots. The owner merges; the factory never
does. One git worktree and branch per job, and the job's state is its spec
folder `specs/NNN-slug/`.

Before this date it was an adaptation of
[zazencodes' software-factory-claude-code](https://github.com/zazencodes/zazencodes-season-3/tree/main/src/software-factory-claude-code):
its own spec writer, four parallel reviewers and an approver that merged to
`main` locally. Those agents are gone; see git history.

A repo needs an `AGENTS.md`, `CLAUDE.md` or README that says how to set up a
fresh checkout, start the app on a given port and run the tests, plus an
`origin` on GitHub and a signed-in `gh` for the pull request.
