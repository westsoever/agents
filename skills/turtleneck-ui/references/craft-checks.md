# Craft checks

Use after the task walkthrough. These checks are leads. Compare with the product's own scale first. Use the suggested numbers as starting points when there is no product scale, and apply the evidence test in step 4 before reporting a finding.

## Grouping and spacing

- **Between-group gap is bigger than within-group gap.** A label sits closer to its own input than to the previous field (for example 8px label-to-input, 24px field-to-field). When groups have no visible divider, spacing is the only grouping signal, so equal gaps mean ambiguous grouping. Typical bands when the product has no scale: related items 8 to 16px apart, loosely related 24 to 32px, separate sections 48 to 64px.
- **Spacing grows outward.** Innermost gaps are smallest (icon to label), then component padding, then gaps between groups, then section padding. If you can't tell the groups apart when you squint at the screenshot, the gaps are too similar.
- **No flush edges.** Every container (page section, hero, card, panel, CTA row, toolbar) has deliberate top, bottom and side inset at phone and desktop widths. A button sitting on the bottom edge of its section, text touching a card border, or a heading glued to the top is a finding.
- **Spacing scale.** Compare gaps that serve the same purpose. If the product lacks a spacing scale, compare recurring steps and measure whether outliers change grouping or consistency.
- **Same-type siblings match.** Cards, rows, buttons and list items of one kind share padding, gap, height and radius.
- **Large gaps.** Check whether the extra space creates useful separation, accommodates a reachable state or makes related content look disconnected.
- **Separation by spacing first.** If spacing or a background change already groups two things, a border or divider on top is a second carrier for one job.
- **Don't stretch to fill.** Content that needs 600px does not need to be 1200px. Sidebars, icons and avatars can be fixed; main content flexes and needs `min-width: 0`. Page gutters are about 16px on phone and 32px or more on desktop; a content max-width keeps line length in range.
- **Scales differ between products.** Some use an 8px unit with 4px for dense UI, others the 4-step scale above, and radii run from 4/8/16 to 8/16/32. Infer the product's own and check consistency against it, not against these.

## Alignment

- **Edges that should line up do.** Left edges of labels, inputs and body text share one line. Check by measuring, not by eye.
- **Mixed sizes on one line align by baseline,** not by vertical centre.
- **Icons** sit on the text baseline or centre on the line box, from one family and one stroke weight; optical balance beats mathematical centring for play, arrow and round shapes.
- **Left-aligned reading text.** Avoid justified body text and centred paragraphs (centre only a line or two). Avoid several alignment axes on one screen.
- **Numbers in columns** are right-aligned and use tabular figures; text columns are left-aligned. Centred headings over left-aligned body text need a reason.

## Hierarchy

- **One primary emphasis per view.** If two elements shout equally, neither wins. Squint, or blur the screenshot: what still stands out should be what matters.
- **Levels are distinct.** Neighbouring hierarchy levels differ in size by about 1.5x or in weight and contrast by a clear step. Flat hierarchy (everything 14 to 16px, same weight) is a finding.
- **Know which signal does the work.** Size, colour, weight, space around an element, position and depth all carry emphasis, roughly in that order. Name the one that creates the hierarchy, and check that the others don't fight it.
- **Emphasise by de-emphasising.** A loud screen is often fixed by quieting the secondary things, not by enlarging the primary.
- **Colour, weight and motion are scarce.** More than two weights on one screen, or an accent colour on most elements, cancels the signal.
- **Buried action.** The main action is visually quieter than the content around it.

## Type

- **A small set of sizes,** each used for one role (heading, label, body, caption). A size outside the scale is drift; nudging 15px to 16px beats adding a step. About four sizes cover most screens (six at most), with two typefaces at most.
- **Same role looks the same** everywhere: all card titles, all form labels.
- **Size floor:** nothing readable below 12px, and form inputs at least 16px on mobile (smaller makes iOS zoom in on focus). These two can overrule the system. Body text defaults to 16px, or 14px in dense desktop UI; a smaller body size is a finding only when the product has no scale of its own.
- **Line length** 45 to 75 characters for body text (about `max-width: 65ch`).
- **Line height shrinks as size grows:** about 1.5 to 1.65 for body, 1.1 to 1.25 for headings 24px and up, about 1.0 to 1.1 for display. Body line height on a display heading, or the reverse, is a finding.
- **Headings** avoid one-word last lines (`text-wrap: balance`). Large type shrinks faster than small type on mobile (for example a 45px headline and 18px body on desktop become about 24px and 16px).
- **Weights and letter-spacing:** tighten large headings slightly, widen all-caps slightly, and don't track body text.

## Components and states

- **Same control, one look and one behaviour.** A second style of the same control needs a reason.
- **Nested radii are concentric:** inner radius is about outer radius minus the padding between them. Two equal radii on nested boxes make the corners look pinched.
- **Interactive accents.** Check whether an accent applied to both labels and controls makes them look alike. Check the other cues the product supplies, such as underlines, borders or placement.
- **Lightest separator that works.** Shadow, border and tinted fill on every container is three carriers for one job; keep one.
- **Shadows come from one scale,** light from above, tinted rather than pure black. A white card on a grey ground often needs no shadow.
- **Interactive things look interactive without hover.** A signifier that exists only on hover is invisible on touch. Hover and focus changes don't shift neighbours or spill outside their container.
- **Every state the task reaches exists:** default, hover, focus, active, disabled, loading, empty, error, success. A missing state is a finding only if the user can reach it.
- **Motion fits the movement.** Ease-out when something enters, ease-in when it leaves, ease-in-out when it moves; linear only for progress and loops. About 100 to 150ms for taps and toggles, 150 to 200ms for tooltips and popovers, 200 to 300ms for panels, 300 to 500ms for page changes. Closing is faster than opening.
- **Feedback is fast and fits the wait.** Taps and toggles respond within about 100ms. Content that takes over a second shows a skeleton that matches the page's structure; short actions get a spinner or progress. Nothing stays silent.
- **Touch targets** at least 44px (48px for primary mobile actions), with at least 16px between adjacent buttons.
- **Tables:** column widths don't jump as data changes; text columns left, number columns right; a sticky header when the table scrolls; striping or borders for row separation, not both.
- **Overlays:** width fits the content (about 480px for a form, 640px for content, 960px for complex work), 24 to 32px padding, a close control that is always visible, and Escape closes. Check the primary action's side against the platform's convention.
- **Navigation:** the active item is obvious (fill plus weight, not colour alone). Icons share one size (20 to 24px) and stroke weight.
- **Dark mode,** if it exists, is checked on its own. States and borders are redesigned for it, not inverted from light. Primaries are slightly desaturated, depth comes from lighter surfaces instead of shadows, and text is off-white.

## Buttons, forms and cards

- **One dominant action per decision area.** Secondary is outlined or quiet, never a second solid fill and never light grey (it reads as disabled). Destructive has its own treatment, not a quieter secondary.
- **Placement:** the primary action's side follows the platform and the product's own screens (it differs between platforms, and between dialogs and forms); a mismatch with the product's other screens is the finding. On phone, buttons stack from most to least important and the main one can span the width.
- **Controls share a size class.** A button beside an input has the same height (about 32, 36, 40 or 48px). Button horizontal padding is about twice the vertical.
- **Loading keeps the context.** A pending button shows "Saving…", not a bare spinner. A disabled button has a visible reason nearby.
- **Icon beside text** matches its weight and size; when it can't, lower its contrast.
- **Forms:** one column; labels above fields; a label sits closer to its own field than to the previous one; field width matches the expected input (a 4-digit code is not full width); errors sit by the field with an icon, not colour alone.
- **Cards in a row** share radius, padding and image ratio, and similar text length so baselines line up across the row. Deeper shadow on one card implies it's clickable, so use it only for that. The gap between cards is larger than the padding inside them, and card actions sit in one consistent place (header or bottom), not scattered.

## Content and fit

- **Real content fits.** Test the longest name, a very short one, and an empty one. Text containers truncate, clamp or wrap on purpose; flex children can shrink (`min-width: 0`).
- **Translated text fits:** allow 30% growth for German, and watch the line-breaking rules of Japanese and Korean.
- **Images** have explicit dimensions or an aspect ratio, so the page doesn't jump when they load.
- **Phone and desktop** both checked, with nothing scrolling sideways and no fixed-width element wider than the viewport. Check 320px too, and that no elements overlap or collide on phone.

## Systemic drift (fix at the root)

When a value is off, say which kind it is, and fix it at the narrowest correct level:

- **Missing token:** a value used in many places with no name. Add the token.
- **One-off:** a hand-built element where a shared component exists. Swap to the component.
- **Local defect:** one place that is incomplete or inconsistent. Fix there.
- **Conceptual mismatch:** the pattern differs from comparable screens in the same product. Raise it as a `Decision:`, not a pixel fix.
- **System gap:** the system has no token or component for this, or one of its tokens breaks a floor (a 36px control, 12px body text, text under 4.5:1). Report it against the system, as a `Decision:`, and propose the addition. Don't patch the page around it.

Use a flagged value to locate what to inspect. Confirm the condition in the render and check it against the design's intent before reporting.

## Not in scope here

- Task flow, confirmations, error recovery and copy: the review skill, `turtleneck`.
- Cognitive load and number of choices: the review skill.
- Decoration with no job, template patterns and generic styling: `turtleneck-deslop`.
- Contrast ratios on the page, keyboard order, accessible names and screen reader output: the review's Access and Contrast checks, or a dedicated accessibility audit. This skill raises contrast only when a token itself breaks the floor, as a system gap.

## Where these checks come from

Paraphrased and combined from public design guidance: Refactoring UI and Practical UI (spacing and hierarchy rules), the Web Interface Guidelines from Vercel Labs (content handling, typography details), the critique skills in Owl-Listener's designer-skills collection (composition, hierarchy, typography, density) and Paul Bakaus's impeccable (polish and drift classification) and Peter Bamuhigire's Practical UI Design skill (container insets, buttons, forms). No text is copied; check each source's licence before reusing its wording.
