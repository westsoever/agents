---
name: spec-tasks
description: Turns a feature spec (specs/NNN-slug/spec.md) into a dependency-ordered tasks.md - numbered tasks (T001) with exact file paths, grouped by user story, parallel-safe ones marked [P], so one or several agents can build it. Step 3 of the spec flow (spec-specify, spec-clarify, spec-tasks, spec-converge). Use when the owner types /spec-tasks, says "break this spec into tasks", "make the task list", or before handing a spec to a builder agent.
---

# /spec-tasks: the build order

Adapted from GitHub spec-kit (`templates/commands/tasks.md` + `tasks-template.md`, MIT, see
LICENSE in this folder). Flow and conventions: see `/spec-specify`
(`~/.agents/skills/spec-specify/SKILL.md`). There is no plan.md: the spec's "Touch points" plus
reading the code replace it.

## Steps

1. **Find the spec** (folder in the input, else newest `specs/NNN-*/spec.md`). Missing →
   `/spec-specify` first. Open `[NEEDS CLARIFICATION]` markers that change what gets built →
   stop and suggest `/spec-clarify`. An existing tasks.md → ask before replacing it.
   **Several specs: one subagent per spec, started together**, after these checks. Each writes only
   its own tasks.md and reports what it needs from, or contradicts in, the other specs.
2. **Read** the spec, the repo rules (`AGENTS.md` / `CLAUDE.md`), and the code named in Touch
   points. Confirm each path exists; find the right path for anything new by following the
   repo's existing layout.
3. **Write `specs/NNN-slug/tasks.md`** with the format below:
   - **Phase 1 Setup**: only if the feature needs new scaffolding.
   - **Phase 2 Foundation**: what every story needs first (shared data, types, routes). Nothing
     story-specific.
   - **One phase per user story**, in priority order (P1 first). Each ends in a checkpoint: the
     story works and can be checked on its own.
   - **Last phase Polish**: docs, cleanup, cross-story checks.
   - Every task: `- [ ] T001 [P] [US1] <imperative> in <exact path>`.
     `[P]` only when it touches different files from the other open tasks and needs none of them.
     `[USn]` only on story-phase tasks.
   - Tests: add test tasks where the repo rules ask for tests, or for non-trivial logic; put
     them before the code they test.
   - Every FR-### and every acceptance scenario must be covered by at least one task; name the
     reference in the task when it isn't obvious (`per FR-004`).
4. **Report**: path, task count per phase, which tasks can run in parallel, the suggested first
   slice (usually Phases 1-3 = US1), and the next step (build, then `/spec-converge`).

## Format

```markdown
# Tasks: <Feature name>

**Spec**: specs/NNN-slug/spec.md · **Format**: `[ID] [P?] [Story] description`

## Phase 1: Setup
- [ ] T001 <task> in <path>

## Phase 2: Foundation
**Blocks every story.**
- [ ] T002 <task> in <path>
- [ ] T003 [P] <task> in <path>

## Phase 3: US1 - <title> (P1)
**Goal**: <what it delivers> · **Check**: <how to verify on its own>
- [ ] T004 [P] [US1] <test task> in <path>
- [ ] T005 [US1] <task> in <path> (after T004)
**Checkpoint**: US1 works on its own.

## Phase 4: US2 - <title> (P2)
...

## Phase N: Polish
- [ ] T0xx <task>

## Order
- Phase 2 needs Phase 1; every story phase needs Phase 2; stories can then run in parallel.
- <any cross-story dependency>
```
