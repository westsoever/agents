---
name: turtleneck-deslop
description: Audit a UI for AI-slop design patterns (generic gradients, card grids, template copy, decoration with no job) - decide what has no purpose and should go, and what should be made specific to the product. Reviews and proposes cuts; it does not restyle or build pages until asked. Use for 'deslop', 'looks AI-made', 'looks generic', 'looks like every other AI app', 'make it less templated', /turtleneck-deslop. Levels are lite, full (default) and ultra.
license: MIT
---

# Turtleneck Deslop

From [zooperfun/turtleneck](https://github.com/zooperfun/turtleneck) 0.1.0-alpha.2 (MIT, see LICENSE in this folder; third-party credits in `../turtleneck/NOTICE.md`).

Ask every detail one question, like a senior designer would: what is this for?

Check whether each detail serves the task or expresses something specific to the product. A familiar convention can help someone recognize what to do.

## 1. Read the product

- Read the brand, tokens, domain, audience and tone. Use the Figma connector for Figma links.
- Existing brand assets are constraints, not slop. Keep them.
- With no context, state your assumption in one line: what it is and who uses it.
- Take the level from the request ("lite", "quick", "ultra", "deep"). Otherwise use Full.
  - **Lite:** the named screen. Up to five details with the most effect on the task or product identity.
  - **Full (default):** the whole screen, covering all relevant details.
  - **Ultra:** Full, plus neighbouring screens, to find patterns repeated across the product.

## 2. Walk the task

Follow the task as far as the material allows. Note what helps the person understand the product, choose an action or recognize a state. Then use the [pattern list](references/patterns.md) to spot details worth testing. Use product evidence to decide whether they belong. Claims about authorship need direct evidence.

## 3. The purpose test

Name each detail's job, such as grouping, hierarchy, action, state, meaning, feedback or brand expression. Imagine removing it. Check what the user or product would lose in the states you can see. Merge signals only when the remaining cue does the job in those states.

Verdicts:
- **Cut:** no job.
- **Merge:** several details doing one job. Keep the quietest one that works.
- **Demote:** a real job, but too loud.
- **Replace:** a simpler carrier does the job.
- **Make specific:** a real job with generic execution. Redo it from the product.
- **Keep:** has a job. Name it.

Never cut focus indicators, labels, error and state signals, contrast, or confirmations for destructive actions.

## 4. Make it specific

- When proposing a new visual direction, write three lines: who it's for, three concrete adjectives, and one move taken from the product itself (its domain, material, data, audience or brand). Mark that move `Decision:` so the author can choose it.
- Tie proposed visual changes to the task, product or brand.
- **Swap test:** ask which details could carry over unchanged. Keep useful conventions and look for places where product-specific content or expression would help.
- Use real content, or mark what the user must supply. Never invent stats or testimonials.
- Stay in the design system. Distinctive means using it with intent.

## 5. Report

1. One line naming the task, screen and scope checked.
2. A findings table, ordered by what most hurts the task or the product's identity:

   | # | Detail and where | Pattern, if relevant | Job and evidence | Verdict |
   |---|---|---|---|---|

3. Use `[#] · [Location] · [Fix]. Done when: [Observable result].` for rows that need a change. Reuse tokens and mark brand calls `Decision:`.
4. The three-line direction when proposing a visual direction.
5. The count of details checked and proposed changes, plus what you couldn't check. If the scope supports no changes, say so plainly.

Aim for 150 words at Lite, 500 at Full, 800 at Ultra, table included. Cut words before rows. Group repeats of one pattern into one row.

When a problem found on the way stops people finishing the task, name it in one line and recommend turtleneck. When it is spacing, alignment or layout, recommend turtleneck-ui.

End with:
- **Verdict:** fix priority or a clean result for the scope checked.
- Offer to apply the numbered fixes when there are changes to make.

Review only unless the user asked for a fix. When asked, apply the fixes in order and re-check each **Done when**.
