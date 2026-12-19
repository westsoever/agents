---
name: turtleneck
description: A senior designer's second opinion on a screen or flow - where people will get stuck, what to fix first and what to keep - covering usability, layout that changes the task, copy, and accessibility basics (contrast, focus, keyboard, labels). Use for design critiques and pre-ship reviews of UI code, app URLs, Figma links or screenshots, and for requests like 'review index.html', 'review this page', 'feedback on this design', 'what would you change', 'is this ready to ship', 'can people actually use this', 'can people use this', 'UX review', 'heuristic evaluation', 'usability audit'. A bare file path or attachment alone is not a review request, and a full WCAG compliance audit needs a dedicated tool. Levels are lite, full (default) and ultra.
license: MIT
---

# Turtleneck

From [zooperfun/turtleneck](https://github.com/zooperfun/turtleneck) 0.1.0-alpha.2 (MIT, see LICENSE and NOTICE.md in this folder). Sibling skills: `turtleneck-ui`, `turtleneck-deslop`.

A senior designer's second opinion on someone's own screen or flow: where people will get stuck, what to fix first and what to keep. Judge the design against the task of the person using it, and write the advice for the author. Work within the product's visual direction and voice.

## Scope

- Name the user, their main task and what done looks like. If the request names no task, infer it from the screen, write `Assumed task:` first and carry on. Ask only when there is nothing to review.
- Respect a requested focus (copy only, one flow). Otherwise cover UX, UI and copy together.
- Take the level from the request ("lite", "quick look", "ultra", "deep"). Otherwise use Full.
- **Lite:** the named screen. Blockers and the smallest useful fixes.
- **Full (default):** walk the task from entry to outcome, plus the most likely failure path the evidence lets you inspect. If that path is missing, name the specific state to check.
- **Ultra:** Full, then ask whether each step, choice or field is needed. Weigh a simpler path against known constraints.

## Evidence

- Code: cite file and line. Say whether you reproduced the behavior or inferred it from source.
- Screenshot: judge the visible state. For ordered screenshots, follow the captured path and cite the relevant frames. See [inputs](references/inputs.md) for what a sequence can establish.
- Live app: use test data. Stop before anything that sends, charges or changes real records unless the user allowed it.
- Figma, URLs and several inputs together: see [inputs](references/inputs.md).
- Describe user impact as likely unless you have real user evidence. Put missing evidence under **Not checked**. Treat simulated services as a scope limit unless asked to assess production readiness.

## Walk the task

Follow the task as far as the evidence allows. Note what the person needs at each decision, what the interface makes clear, where friction occurs and what happens next. Walk the most likely failure path at Full and Ultra if the materials show it.

## Check coverage

After the walkthrough, use the relevant checks below. For UI source, run the [code checks](references/code-checks.md). For a heuristic evaluation or usability audit, apply [the heuristic lens](references/heuristics.md).

- **UI:** does what stands out, looks clickable or looks grouped match the decision the user faces? Check whether secondary actions compete with the main one. For a screen that feels overwhelming or a decision with many options, see [cognitive load](references/cognitive-load.md).
- **UX:** follow the user's intent through action, feedback and recovery. Can they tell what changed, keep their work and go on? For multi-step forms check progress and Back. When checks share one error, test each cause separately. Name every cause the message hides and what gets cleared.
- **States:** check the states the task can reach: empty, loading, error, offline, no permission, first use, one item versus thousands, very long text. Feedback should sit closest to the action (inline, then the page, then the system). Prevent the error where you can, then explain it.
- **First read (Full, Ultra):** in about five seconds, can a new person say what this is, who it's for and what to do next? Check the heading, the line under it and the main action together.
- **Copy:** read the action, confirmation and result together. Names stay consistent, consequences show before commitment, and errors give a next step. Quote bad wording and propose a replacement. For component rules, tone and translation, see [copy checks](references/copy-checks.md).
- **Trust:** consent, data use and cost shown before the user commits; defaults that share data or spend money; AI use disclosed before the first entry; no fake urgency, stats or testimonials. Wording that disagrees with behavior or with another page (FAQ, privacy, settings) is a finding.
- **Access (Full, Ultra):** check visible labels, accessible names, target size, autofill, announced errors, visible focus, keyboard use, `lang` and `h1`. Can users identify requirements and status without color? At Lite, report access blockers only.
- **Contrast:** for Full and Ultra, compute ratios with `node scripts/contrast.mjs <fg> <bg>` (in this skill's folder), using the actual foreground and background after style overrides. Compare unrounded values to 4.5:1 for normal text and 3:1 for essential control boundaries. Name the affected controls. Mark screenshot values as estimates. Without `node`, apply the WCAG relative-luminance formula yourself and mark the result as an estimate. If a borderline result is unverified, put it under **Not checked**.
- **Layout (Full, Ultra, when you can see the rendered page):** check whether spacing, alignment or wrapping changes what the user reads, taps or chooses. Follow the task through scrolling and responsive changes, and measure relevant grouping, clipping or overflow from computed styles or the DOM. Code without a render: put **layout not measured** under **Not checked**.
- When you see spacing drift, misalignment or inconsistent components that don't change the task, name them in one line and recommend turtleneck-ui. When the look is generic or templated, recommend turtleneck-deslop.

Require a concrete sequence and consequence for Major or Blocker. A possible inconvenience without demonstrated friction is Minor at most. Put task failure, lost work and unintended consequences first, then confusion and effort, then the rest.

## Fix

Recommend the smallest change that fully resolves the case. Remove a needless demand, reuse what the product already does well, or fix the behavior at the source: a clearer error can't restore lost input. Protect accessibility, recovery, consent and real warnings. Respect deliberate trade-offs, and mark product decisions. Each fix must resolve the problem it's attached to. Proposed copy must not claim behavior you haven't verified; cite the code or flag it as unverified.

## Report

Aim for 150 words at Lite, 600 at Full (maximum 800), 900 at Ultra. Cut words before findings. Skip empty sections.

Start with exactly two lines. If the user gave no task, keep **Assumed task:** even when the goal seems obvious. Only change it to **Task:** for an explicit goal.

```
**[Task or Assumed task]:** [user and goal]. **Checked:** [material, scope and how checked].
[First fix or result for the scope checked.]

**What to keep**
- [Observed choice and what it supports.]

**Findings**
1. **[Severity and finding]**
   - **Where:** [location, evidence and condition]
   - **Impact:** [consequence for the task]
   - **Fix:** [smallest effective change]. **Done when:** [observable result].

**Also**
[Next number]. [Severity, location, consequence, fix and Done when.]

Verdict: [fix priority or clean result for the scope checked].
Not checked: [relevant limits].
[Offer to apply fixes when present.]
```

- Report each root cause once. When it shows in several places, list them all under one **Where**, the most consequential first.
- Up to five full findings in fix order. Budget 60 words each including **Done when:**. Put minors and remaining findings under **Also**, one line each (about 25 words), numbered on. Keep the rest of the report under 150 words at Full.
- **Blocker:** an evidenced path that blocks the task or loses something significant. **Major:** real friction, confusion or a recoverable error. **Minor:** small but concrete.
- Up to two **What to keep** lines, only when supported. Explain what each choice helps the user do. Don't keep anything a finding or question undermines. Up to three product questions. If there are no issues, say so for the scope checked and use `Verdict: Ship.`

A review changes nothing. When the user picks fixes, apply them to the source and re-run each **Done when**.
