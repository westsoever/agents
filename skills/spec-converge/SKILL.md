---
name: spec-converge
description: Checks the code against a feature's spec.md and tasks.md (specs/NNN-slug/) after it was built, lists every gap (missing, partial, contradicts, unrequested) by severity, and appends the remaining work as new tasks to tasks.md, or reports "Converged". Read-only for code and spec. Step 5 of the spec flow (spec-specify, spec-clarify, spec-tasks, spec-converge). Use when the owner types /spec-converge, asks "is the spec done?", "did the builder do everything?", "check the build against the spec", or after a builder agent says it is finished.
---

# /spec-converge: does the code match the spec?

Adapted from GitHub spec-kit (`templates/commands/converge.md`, MIT, see LICENSE in this folder).
Flow and conventions: see `/spec-specify` (`~/.agents/skills/spec-specify/SKILL.md`).

## Hard rules

- **Append only.** The only write is a new `## Phase N: Convergence` section at the end of
  tasks.md. Never edit spec.md, never change or renumber existing tasks, never touch code.
- **Checked boxes are not evidence.** Verify every task and requirement in the code itself.
- Nothing missing → leave tasks.md byte-for-byte unchanged and say so.

## Steps

1. **Find the folder** (input, else newest `specs/NNN-*/`). spec.md or tasks.md missing → stop
   and name the step to run (`/spec-specify` or `/spec-tasks`).
   **Several specs: one subagent per spec, started together** (at most 3 at once when they run
   tests). Each appends only to its own tasks.md.
2. **Collect intent**: every FR-###, buildable SC-###, acceptance scenario (`US1/AC2`), edge case,
   Touch point, and task (with its paths). Repo rules (`AGENTS.md` / `CLAUDE.md`) count as MUSTs.
3. **Scope**: the files named in Touch points and tasks, plus a search for each requirement's key
   terms. Don't wander beyond that.
4. **Assess** each item against the current code. A finding only where there is a gap:
   - `missing`: not there at all.
   - `partial`: there, but doesn't fully meet it.
   - `contradicts`: does something the spec or repo rules forbid.
   - `unrequested`: work nobody asked for (flag it; never delete it).
   Severity: **CRITICAL** = breaks a repo-rule MUST, or blocks a P1 story; **HIGH** = missing or
   partial core requirement / acceptance; **MEDIUM** = secondary partial, or unclear unrequested
   work; **LOW** = polish. Run the tests the tasks named, if cheap, and use the result as evidence.
5. **Show the findings first**:

   | ID | Gap | Severity | Source | Evidence (file/area) | Remaining work |
   |----|-----|----------|--------|----------------------|----------------|

   plus counts: items checked, findings by gap type and severity.
6. **Append** (only if there are findings): `## Phase N: Convergence` (N = last phase + 1), one
   task per finding, CRITICAL and HIGH first, IDs continuing after the highest existing one:
   `- [ ] T043 <imperative> per <FR-003 | US1/AC2 | SC-002 | repo rule> (<gap type>)`.
   A previous Convergence phase stays as it is; add a new one below it.
7. **Report**: either "Converged: the code meets the spec and tasks" with the counts, or how many
   tasks were appended, and the next step (build those, then `/spec-converge` again).
