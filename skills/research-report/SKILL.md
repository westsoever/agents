---
name: research-report
description: Turns findings into a simple, well-set PDF report, written in LaTeX with a title page, abstract, charts and tables. Has no fixed table of contents - the sections follow from the findings, and nothing relevant gets filtered out. Input is the research in the current chat, a note, a folder, or any mix the owner points at. Use when the owner types /research-report, or asks to "make a report/PDF of this research", "turn this into a report", "compile the research into a .tex/.pdf".
---

# /research-report

Write the findings up as a PDF, in LaTeX. This skill supplies the typesetting: a preamble, chart
styles, a title page and a build script. The findings decide the sections and their order.

```
/research-report                       # everything found in this chat
/research-report <note, file or folder>
```

## 1. Collect everything first

The common failure is losing findings between the research and the page, so take stock before
writing. In a scratch file, list every finding, number, caveat, disagreement, correction, dead end
and source, one per line, from:

- the whole session, not only the last answer: earlier answers, corrections made later (the latest
  version wins), and results that were read but never reported. After a compaction, read the
  transcript in `~/.claude/projects/`;
- every file the owner pointed at, working files included.

Leave something out only if it is wrong, a duplicate or off topic, and tell the owner what and why.
Length is not a reason: put detail in a table, a chart or an appendix.

## 2. Let the findings decide the shape

Group the list into the sections a reader would want, and name each after what it says. Add, merge
or drop sections freely.

Only the frame is fixed, and `template.tex` already has it:

1. **Title page**, alone on page 1: title, subtitle, author Lennert Jessen, date, publisher
   Sunseekerlabs. Fill in `\reporttitle`, `\reportsubtitle` and `\reportdate`.
2. **Abstract** in running text, never an "In short" list: the question, how it was answered, the main
   findings, and how sure they are.
3. **Section 1 on a fresh page** (`\newpage` before it).
4. **Sources on a fresh page** (`\newpage` before them).

Write plain, short sentences and explain terms on first use. These rules always hold:

- Every fact has a source (`\cite`). Your own reasoning is welcome, and is worded as such.
- Shortening never makes a claim stronger or drops a caveat that changes its meaning. Say what was
  only skimmed or could not be opened.
- The report never says that Claude or any AI wrote it or helped: not in the text, the limits section,
  the title page or the PDF file details. The author is Lennert Jessen.
- Private facts (the owner's files, repos, accounts) stay out unless the owner asked for them.

## 3. Draw what is easier to see

Use a chart when numbers are compared and a table when items share the same attributes. Prose does
the rest. Bars start at zero, the title states the finding, and the note under it names the source and
sample. Only put numbers in one chart if they measure the same thing; numbers from different studies
get separate charts or a note saying so.

`template.tex` has working examples: `\chart{title}{plot}{source}`, the `bars` and `stacked` styles,
a table and a source list. Any other pgfplots or TikZ figure is fine too.

## 4. Write the draft

Copy `template.tex` to `<place>/<slug>.tex`, replace its body, and keep or change the preamble
(two colours, `accent` and `soft`; use the project's own if it has them). Body text is
10pt Computer Modern (as Latin Modern) and the heading sizes are in proportion to it, so change them
together.

- **Place:** where the owner says; else `report/` next to the source note; else the current
  project's folder for research or docs. Don't overwrite another report, and don't put it in a
  folder that a push publishes.
- **Escape** `% & $ # _` with a backslash. Quotes are ` ``x'' `, ranges `--`.

## 5. Humanize it once

When the first full draft is written, invoke the `humanizer` skill on the `.tex` in file mode, once.
Give it these limits with the file:

- **Keep the register scientific:** neutral, precise, third person or "we". Keep technical terms, and
  add no opinions, humour or chatty phrasing.
- **Keep hedges and caveats** ("suggests", "in one study", "not significant", sample sizes). They carry
  meaning and are not filler.
- **Change prose only:** the abstract, body, headings, chart titles and notes, and table text. Leave
  commands, `\cite` keys, labels, numbers, chart data, direct quotations, source titles and links as
  they are. The bold lead-ins in lists may stay.

## 6. Build and look

```bash
bash ~/.agents/skills/research-report/scripts/build.sh <slug>.tex
```

It installs missing LaTeX packages without sudo, builds twice, and prints
overfull boxes and undefined references. Fix both. Then render the pages
(`pdftoppm -r 70 -png <slug>.pdf <scratch folder>/p`) and look at every one: overlapping labels,
charts split from their title, text in the margin, nearly empty pages.

## 7. Check against the list

This comes after the humanizer, so it also catches a fact, number or caveat lost in the rewording.

Go through the list from step 1: each line is in the PDF, or in the "left out" list with a reason.
Then go the other way: each number and claim in the PDF is in the list and matches its source.

Report the PDF path, page count, what was left out and what is uncertain. Don't commit the report
unless asked.

## Logo (only if asked)

Work from an SVG or font file, never a screenshot. `python3 -I scripts/svg2tikz.py mark.svg` prints
TikZ `\fill` lines (TikZ's own `svg.path` draws arcs the wrong way round). XeTeX can't read
`.woff2`; convert it with fontTools first. Worked example:
`~/cos/02-projects/tamari/report/copycat-protection.tex`.
