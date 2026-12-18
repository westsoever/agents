# Code checks

Use when the input is UI source. These are quick checks against the markup and handlers, to back up the Access and UX checks. Report a miss only where it affects the user, cite file and line, and say whether you reproduced it or read it from source. A miss that no user can reach is Minor at most.

## Names, roles and structure

- Icon-only buttons have an accessible name (`aria-label` or visible text).
- Every form control has a label (`<label>` or `aria-label`). Placeholder text is not a label.
- Actions use `<button>`; navigation uses `<a>` or the router's link. A `<div onClick>` has no keyboard or screen-reader behaviour.
- Images have `alt`; decorative images use `alt=""`. Decorative icons are hidden from assistive tech (`aria-hidden="true"`).
- Use semantic HTML before ARIA. Headings run in order with one `h1`. Long pages have a skip link to the main content.
- Async updates the user needs to notice (toasts, validation, "saved") are announced (`aria-live="polite"`).
- Meaningful video and audio have captions or a transcript, and controls work from the keyboard.

## Focus and keyboard

- Every interactive element has a visible focus style. `outline: none` needs a replacement.
- Prefer `:focus-visible`, so the ring shows for keyboard users and not on every click. Compound controls use `:focus-within`.
- Sticky headers, footers and overlays must not cover the focused element.
- Anything with a click handler also works with Enter or Space.
- Drag, swipe and pinch gestures have a tap or keyboard alternative unless the gesture is the point.

## Forms

- Inputs have `name`, `autocomplete` and the right `type` and `inputmode` (`email`, `tel`, `numeric`).
- Never block paste. Turn off spellcheck on emails, codes and usernames.
- A checkbox or radio and its label share one hit target, with no dead gap between them.
- The submit button stays enabled until the request starts, then shows progress. Errors appear by the field, and focus moves to the first error on submit.
- Unsaved changes are protected when the user navigates away.
- Use `autoFocus` sparingly: desktop only, one primary input, not on mobile.

## Motion

- `prefers-reduced-motion` is honoured: reduce or remove animation, and stop decorative loops.
- Animations can be interrupted by user input.
- Autoplay motion longer than about 5 seconds next to other content has a pause control.

Easing and timing are craft, not task: `turtleneck-ui` checks them.

## State, links and touch

- The URL reflects state a user would want to keep or share: filters, tabs, pagination, an open panel. Back, reload and a shared link keep the view.
- Links are real links, so Cmd/Ctrl-click and middle-click work.
- Destructive actions ask for confirmation or offer undo. Never delete on a single tap.
- Hover is never the only way to reveal critical functionality. Touch users and keyboard users never see it.
- Modals, drawers and sheets contain scroll (`overscroll-behavior: contain`). Tap handling avoids the double-tap zoom delay (`touch-action: manipulation`).

## Not covered here

Performance rules (virtualised long lists, preconnect, font preload, batching DOM reads and writes) are engineering checks. Mention one only when the user feels it: visible jank, a layout jump while loading, or a screen that stalls on a long list.

## Where these come from

Paraphrased from the Web Interface Guidelines by Vercel Labs (MIT). No text is copied; check the source's licence before reusing its wording.
