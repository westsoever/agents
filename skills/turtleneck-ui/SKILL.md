---
name: turtleneck-ui
description: Check whether a UI is built well - spacing, alignment, hierarchy, type, component consistency, states, and how text wraps and overflows at phone and desktop widths - and give measured, exact fixes. Reviews first and changes nothing until asked. Use for 'check the spacing', 'is this aligned', 'something looks off', 'why does this look off', 'pixel check', 'polish check', 'craft review', /turtleneck-ui. For whether people can finish the task, or for contrast, focus and keyboard access, use turtleneck. Levels are lite, full (default) and ultra.
license: MIT
---

# Turtleneck UI

From [zooperfun/turtleneck](https://github.com/zooperfun/turtleneck) 0.1.0-alpha.2 (MIT, see LICENSE in this folder; third-party credits in `../turtleneck/NOTICE.md`).

Check how layout, spacing, type and components support reading, scanning and tapping. Ground craft judgments in the product and the task.

Usability holes belong to `turtleneck`. Generic or decorative details belong to `turtleneck-deslop`. This skill checks craft: is each thing where, at the size and in the state, a person expects it?

## 1. Read the system first

- Find the system: CSS variables or a theme or Tailwind config, a `DESIGN.md`, a component library, Figma variables (use the Figma connector for Figma links), and neighboring screens. Read the tokens and shared components before judging a value.
- The system wins on scale and look: a gap, radius or type size that matches it is not a finding, whatever the defaults below say. Three floors still apply: touch targets (44px), readable text size (12px, and 16px for mobile inputs), and contrast (`node scripts/contrast.mjs <fg> <bg>`, in this skill's folder). If the system itself breaks one, report it against the token, as a `Decision:`, not as a defect on the page.
- Nothing documented? Infer the scale from what repeats (the most common gap, radius and type steps) and say so in one line.
- State the assumption: what the screen is for and the main action on it.
- Take the level from the request ("lite", "quick", "ultra", "deep"). Otherwise use Full.
  - **Lite:** one width (the one asked about, else phone). Majors, plus the one drift with the widest root.
  - **Full (default):** phone, desktop and 320px, the stress cases, and the states you can reach.
  - **Ultra:** Full, plus neighbouring screens for consistency, dark mode if it exists, and every state the task reaches.

## 2. Walk the task

Craft cannot be judged from source alone. Flex gaps, wrapping, and long or translated text only show up when the page is drawn.

- At the widths for your review level, follow the task from entry to the visible outcome. Note what the person needs to read, choose or act on at each step, what supports that, and where the layout or interaction gets in the way. Use about 390px for phone and 1280px for desktop when no widths are given.
- Use test data. On live apps, stop before sending messages, charging money or changing real records unless the user authorized that action. List skipped states under **Not checked**.
- Use one browser session for the walkthrough, measurements and follow-up checks. Reuse an available preview and resize or change states in that session. Open a new session only if the current one cannot continue or the tool requires it.
- After the walkthrough, measure relevant gaps, padding, box edges, font sizes and radii from computed styles or the DOM. If the browser supports JavaScript evaluation, run [scripts/measure.js](scripts/measure.js) once at each review width in the same session. Use its output to guide inspection and verify leads in the render.
- Add a targeted check when a specific unanswered question could change a finding, its severity or its fix. Start with a browser interaction or a small JavaScript evaluation in the same session. Write a separate script only if the browser tools cannot complete the check. Reuse earlier measurements and rerun them only if a check failed, the relevant state changed, or a fix needs verification.
- Pick stress cases that can change the task or layout, such as a breakpoint, longer text, translated copy, an empty or full list, or a reachable focus or disabled state.
- **Screenshot only:** label every value **estimated from pixels**. Sample pixels for any size or contrast claim, and ignore drifts under 4px, which scaling or compression can cause.
- **Code without a render:** say **layout not measured**. Review only what the code shows (tokens, classes, hardcoded values) and mark each finding as inferred.

## 3. Check coverage

After the walkthrough, use the [craft checks](references/craft-checks.md) to spot gaps in coverage. Rank findings by what happened in the task.

1. **Layout:** grouping, wrapping, clipping and overlap. Check whether scrolling reveals content where someone would expect it or leaves an action hard to discover or reach.
2. **Hierarchy:** one clear thing to read or do first. Check what stands out against what matters, and whether secondary actions compete with the main one.
3. **Rhythm and alignment:** gaps follow one scale; edges that should line up do; tight groups and generous separation between groups; icons sit on the text baseline and centre optically, not only mathematically.
4. **Type:** a small set of sizes; same-role text looks the same everywhere; line length and line height suit the size; numbers in columns align.
5. **Components:** the same control looks and behaves one way; same-type cards and buttons share padding and radius; nested radii are concentric (inner radius is about outer minus padding); icons come from one family.
6. **States and fit:** default, hover, focus, active, disabled, loading, empty and error each exist where the task reaches them. Targets are at least 44px on touch.

Starting numbers when the product has no scale of its own (defaults, not rules): spacing steps 4, 8, 12, 16, 24, 32, 48, 64, 96; 16px side inset on mobile; type steps about 1.25 apart; body 16px (14px in dense desktop UI, 16px for mobile inputs), line height 1.5 to 1.65, 45 to 75 characters a line; radii 4 / 8 / 16. More in the [craft checks](references/craft-checks.md).

## 4. Check before you report

- Every finding needs a measured value and a place: "card gap is 12px here and 24px on the next card (`Card.tsx:40`)", not "inconsistent spacing".
- Name the cause once, at its root. A drift that appears in six places is one missing token or one one-off component, not six findings. Say which: missing token, one-off that should reuse a component, a local defect, or a gap in the system itself.
- Deliberate deviation (a hero that breaks the scale on purpose) is a keep. Drop what is only your taste, or label it a judgment call.
- Do not report accessibility or usability findings here beyond one line each. Recommend `turtleneck` for usability, and a dedicated accessibility tool or audit for a full WCAG check.

## 5. Report

Use the fields below. Open with the task and evidence limits, then the first fix or the result if none is warranted. Use **Task** when the author supplied it and **Assumed task** when you inferred it. Include **What to keep** only when supported, and omit empty finding sections.

```
**[Task or Assumed task]:** [user and goal]. **Checked:** [material, widths, states and how checked].
[First fix or result for the scope checked.]

**What to keep**
- [Observed choice and what it supports.]

**Findings**
1. **[Severity and finding]**
   - **Where:** [element, location and condition]
   - **Measured:** [value, evidence and consequence]
   - **Fix:** [smallest effective change]. **Done when:** [observable result].

**Also**
[Next number]. [Severity, location, measurement, fix and Done when.]
```

- **Major:** a concrete layout or component problem makes a task step meaningfully harder. For content below the fold, show how its placement makes it hard to discover or reach. **Minor:** a measured craft issue with little or no effect on the task. Rank by consequence, give up to five findings in full, and put minors and remaining findings under **Also**, one line each, with numbering continued.
- Name the smallest fix at the cause and the existing token, component, or responsive rule it can reuse. For layout, try the existing CSS or component pattern first. Add a breakpoint or component state only when the layout or interaction requires it. Mark a shared-system change or component rewrite `Decision:` and explain why it is needed.
- Give every fix a **Done when** check, including one-line items under **Also**. For responsive issues, use the measured width, locale, or state to reproduce the issue and check a nearby size and an existing working case. Base the fix on what actually needs to fit or how the control should behave.
- Aim for 150 words at Lite, 500 at Full, 800 at Ultra. Cut words before findings.

End with:
- **Verdict:** fix priority or a clean result for the scope checked.
- **Not checked:** what you could not render or measure (widths, languages, states).
- `Say "fix 1 and 3", "fix all" or a number to apply.` when there are findings.

Review only until the user asks for fixes. A selection like `fix 1 and 2` is enough to apply those fixes within the proposed scope. Re-measure each **Done when** and report the results. If a fix turns out to need a shared-system change or component rewrite beyond that scope, raise it as a `Decision:` and continue with the other requested fixes.
