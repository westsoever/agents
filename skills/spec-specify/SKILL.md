---
name: spec-specify
description: Writes a feature spec (specs/NNN-slug/spec.md) from a plain description, spec-kit style - user stories with priorities and Given/When/Then acceptance, numbered requirements (FR-001), measurable success criteria, and the code it touches. Step 1 of the spec flow (spec-specify, spec-clarify, spec-tasks, spec-converge). Use when the owner types /spec-specify, says "write a spec for X", "spec this out", "turn this brief into specs", or hands a brief that another agent will build from.
---

# /spec-specify: write the spec

Adapted from GitHub spec-kit (`templates/commands/specify.md`, MIT, see LICENSE in this folder),
cut down to work without the `specify` CLI, its scripts or hooks.

## The spec flow (shared by the four spec-* skills)

1. `/spec-specify <description>` writes `specs/NNN-slug/spec.md`.
2. `/spec-clarify` asks at most 5 questions and writes the answers into the spec.
3. `/spec-tasks` writes `specs/NNN-slug/tasks.md`, ordered by dependency.
4. Build from tasks.md (any agent, any skill).
5. `/spec-converge` checks the code against spec + tasks and appends what is still missing.

Conventions:
- Feature folder: `specs/NNN-slug/` at the repo root. `NNN` is the next free 3-digit number in
  `specs/`; `slug` is 2-4 kebab-case words. One folder per feature.
- **Rules** (spec-kit's "constitution"): the repo's own `AGENTS.md` / `CLAUDE.md`, plus
  `.specify/memory/constitution.md` if it exists. Never write a separate constitution.
- **No plan.md.** The "Touch points" section of spec.md does that job: which existing files,
  components and data the change reaches. It is the only place code names appear in the spec.
- Before committing `specs/` in a repo that publishes part of itself (e.g. a `public.manifest`),
  check that `specs/` stays private. Specs may hold names and emails.

## Steps

1. **Input.** The description is the text after the command, or the brief/file the owner points
   at. Empty → ask for it. A brief with several features → one spec per feature (ask only if the
   split is unclear), each its own folder. **Several specs: one subagent per spec, started
   together.** Give each its `NNN-slug` first, so two don't take the same number.
2. **Read before writing.** Read the repo rules and look up the code the feature touches
   (grep, read the key files). Note what already exists so the spec doesn't ask for it again.
3. **Write spec.md** with the template below. Rules:
   - WHAT and WHY for users. No languages, frameworks or APIs outside "Touch points".
   - User stories in priority order (P1 first); each one testable on its own, so P1 alone is a
     usable first slice.
   - Requirements are numbered `FR-001`… and each is testable. Success criteria `SC-001`… are
     measurable and technology-free ("opens in under 3 s", not "uses a cache").
   - Fill gaps with sensible defaults and list them under Assumptions. Mark
     `[NEEDS CLARIFICATION: question]` only where the answer changes scope, security or the user
     experience and no default is reasonable. **At most 3 markers.**
   - Never invent facts about people (emails, names, roles). Mark them instead.
4. **Self-check** (fix and re-check, at most 3 rounds): no implementation details outside Touch
   points; every FR testable; every SC measurable; every P-story has acceptance scenarios; edge
   cases listed; scope boundary stated.
5. **Report**: the spec path(s), the open `[NEEDS CLARIFICATION]` markers, and the next step
   (`/spec-clarify` when markers or vague areas remain, else `/spec-tasks`).

## Template

```markdown
# Spec: <Feature name>

**Folder**: specs/NNN-slug · **Created**: YYYY-MM-DD · **Status**: Draft
**Input**: "<the owner's description, verbatim or linked>"

## User stories

### US1 - <title> (P1)
<the journey in plain language>
**Why P1**: <value>
**Test on its own**: <how to check just this story>
**Acceptance**:
1. **Given** <state>, **When** <action>, **Then** <outcome>

### US2 - <title> (P2)
...

### Edge cases
- What happens when <boundary or failure>?

## Requirements
- **FR-001**: The app MUST <capability>.
- **FR-002**: Users MUST be able to <action>.

### Key entities (if data is involved)
- **<Entity>**: <what it is, key attributes, relations>

## Success criteria
- **SC-001**: <measurable outcome>

## Assumptions
- <default chosen where the input was silent>

## Out of scope
- <what this feature does not do>

## Touch points
- Exists: `<path>` - <what it does now>
- Changes: `<path>` - <what must change>
- New: <what has to be created, and roughly where>
```
