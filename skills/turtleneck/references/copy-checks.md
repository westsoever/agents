# Copy checks

Use when judging the words on a screen. Read the action, confirmation and result together before judging a phrase. When wording creates friction, quote it, say who it affects and when, and propose a replacement. Ask before changing a factual claim, legal meaning or a term the audience really uses.

## First read

In about five seconds, can a new person say what this is, who it's for, and what to do next? Check the heading, the line under it and the main action together.

- **One fact first.** For each state, decide the one fact the user needs now, the action next, and any context that changes the decision. Everything else is secondary.
- **Give repeated text a job.** Check whether the repetition helps at a new step, in a different state or when the surrounding context disappears.
- **Headings orient the reader.** Check whether the heading and nearby context identify what this section lets the person do or decide.
- **Scannable.** Short chunks, front-loaded sentences, labels that make sense out of context ("See pricing", not "Click here").

## By component

- **Buttons and links:** a verb plus the outcome ("Send message", "Delete 3 files"). Not "Submit", "OK" or "Yes". Links name the destination.
- **Errors:** say what happened, why when it's known, and what to do now. Don't blame the user. Say when their work is preserved. No internal codes as the main message, and don't promise a cause the system can't know. No jokes.
- **Empty states:** first use, filtered to nothing, and waiting for data are different. Each says why it's empty and gives a next action.
- **Confirmations:** the title states the action, the body states the consequence with real numbers ("47 photos"), and both buttons name their action. The safe choice is the primary one. Where recovery is safe, offer undo instead of a dialog.
- **Form labels and hints:** what to enter and its format, before the user types. Explain why when asking for something sensitive ("for delivery updates only"). A placeholder is an example, not a label.
- **Loading:** under about 2 seconds needs no text. Longer names the real operation; past about 10 seconds give an honest time estimate, and past 30 show real progress. Never invent progress.
- **Success:** confirm what completed, and the next consequence only if it changes what to do. Routine success is brief.
- **Tooltips and help:** answer the one question the user has now, in under about 15 words, and never hold essential information.
- **Notifications:** the value comes in the first few words.

## Words that cost trust

- **Jargon.** Plain language reads as more trustworthy. Use the audience's own terms, not internal ones.
- **Vague promises.** "Soon", "thousands" and "limited time" lose to a number or a date. Check that every figure can be backed.
- **One name per thing.** The same concept keeps the same noun, verb and capitalisation everywhere.
- **Tone fits the moment.** Calm and specific for errors and blocks; precise and reassuring for payment, security and health; brief for routine tasks; one step at a time when the user is confused. Read the worst moment (data loss) and the best (a milestone): the voice should stay recognisable while the tone shifts.

## Ethics and trust

- Confirmshaming ("No thanks, I don't want to save money"), fake urgency, manufactured scarcity, pre-checked boxes, and made-up stats or testimonials.
- Costs and consequences shown late. Show the total early.
- Social proof inside a product should feel organic, not like a pasted-in badge.
- **AI features:** say where AI is used and what data it receives, before the user's first entry. Set honest expectations ("based on what you wrote"), mark generated content, and offer a human route when the AI can't help. An empty box that says "Ask anything" gives no starting point.
- **Defaults:** a default that shares data, spends money or switches something on should be stated at the point of choice, in the same words used elsewhere (FAQ, privacy page, settings). A mismatch between them is a trust finding, not a wording slip.

## Translation

- Text can grow 20 to 40% in German, French and Finnish, and shrink in Japanese and Chinese. Check labels, buttons and headings at the longer size.
- Keep button text to one to three words. Avoid idioms, puns and spatial references ("the arrow on the right").
- Dates, numbers and currency come from the locale, not from the string.
- A word with several meanings ("post", "set", "save") needs a note for the translator.

## Not in scope here

- Writing a voice guide or rewriting a whole product's copy. Propose wording for the findings and stop.
- Layout of the text (wrapping, overflow, spacing): `turtleneck-ui`.
- Whether a decorative line should exist at all: `turtleneck-deslop`.

## Where these come from

Adapted from the message-hierarchy and language audit in Paul Bakaus's impeccable `clarify` (Apache-2.0), the interaction skills in the designer-skills collection (MIT), and general UX-writing practice. Paraphrased; check each licence before reusing wording.
