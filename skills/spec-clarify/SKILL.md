---
name: spec-clarify
description: Finds the gaps in a feature spec (specs/NNN-slug/spec.md) and asks the owner at most 5 targeted questions, one at a time, each with a recommended answer, then writes every answer into the spec. Step 2 of the spec flow (spec-specify, spec-clarify, spec-tasks, spec-converge). Use when the owner types /spec-clarify, says "clarify the spec", "what's unclear in this spec", or before building from a spec that still has [NEEDS CLARIFICATION] markers.
---

# /spec-clarify: close the gaps before building

Adapted from GitHub spec-kit (`templates/commands/clarify.md`, MIT, see LICENSE in this folder).
Flow and conventions: see `/spec-specify` (`~/.agents/skills/spec-specify/SKILL.md`).

## Steps

1. **Find the spec.** The folder named in the input, else the newest `specs/NNN-*/spec.md`. Several
   candidates and nothing named → ask which. No spec → tell the owner to run `/spec-specify` first.
   **Several specs: one subagent per spec, started together**, for steps 2-4 only: each returns its
   ranked questions and edits nothing. You ask the owner (step 5) and write the answers (step 6)
   here, spec by spec, because a subagent can't ask him.
2. **Read** the spec and the repo rules (`AGENTS.md` / `CLAUDE.md`).
3. **Scan for gaps.** Mark each area Clear / Partial / Missing:
   - Scope: goals, out of scope, who the users and roles are.
   - Data: entities, identity and uniqueness, lifecycle, volume.
   - Flow: key journeys; error, empty and loading states.
   - Quality: speed, reliability, security and privacy, accessibility.
   - Outside dependencies: services, APIs, their failure modes.
   - Edge cases: failures, conflicts, concurrent edits.
   - Constraints and trade-offs; terms used inconsistently.
   - Done-ness: are acceptance and success criteria testable; vague words ("fast", "simple").
   - Every `[NEEDS CLARIFICATION]` marker.
4. **Pick at most 5 questions**, highest (impact × uncertainty) first. Only ask what changes
   scope, data, UX, tests or security. Skip what a sensible default settles; skip how-to-build
   questions. If nothing qualifies, say "No critical ambiguities" and suggest `/spec-tasks`.
5. **Ask ONE at a time.** Never show the queue. Format:
   - `**Question:** <a full question ending in ?>` (optional `(FR-003)` after the `?`)
   - One sentence: why it matters.
   - Multiple choice: `**Recommended:** Option X - <reason>`, then a table of 2-5 options
     (A, B, C…, plus "Short: your own answer, ≤5 words" when useful).
   - Free answer: `**Suggested:** <answer> - <reason>`, answer in ≤5 words.
   - "yes" / "recommended" / "suggested" accepts the recommendation.
   When `AskUserQuestion` is available, use it for multiple choice (recommended option first,
   labelled "(Recommended)").
6. **After each answer, write it into the spec immediately:**
   - Under `## Clarifications` → `### Session YYYY-MM-DD`, add `- Q: <question> → A: <answer>`
     (create the headings after the top section if missing).
   - Apply it where it belongs: a requirement → Requirements; a role or journey → User stories;
     data → Key entities; a quality target → Success criteria (turn vague words into numbers);
     a failure → Edge cases; a term → use one term everywhere.
   - Replace the statement it settles; remove the `[NEEDS CLARIFICATION]` marker. No
     contradictions left behind.
7. **Stop** after 5 questions, when everything important is settled, or when the owner says
   "done" / "stop" / "proceed".
8. **Report**: questions asked and answered, sections changed, anything important still open
   (list it under "Deferred" with why), and the next step (`/spec-tasks`).
