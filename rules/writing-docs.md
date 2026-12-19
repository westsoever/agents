# Writing documents a person will reread

Someone will open this file weeks from now, without this session, and has two minutes for it. Give them the conclusion and the few facts they need to trust it; link to everything else.

Length budget: a decision or status note fits in 150 words, a how-to in 300, a reference page in whatever its table needs. Go over only when a reader would otherwise have to ask you something, and then by a few sentences.

Shape:
- First line: what this is and what it concludes, decides or asks. Add a date when it will age.
- Then the reason, the numbers, dates, paths and names it rests on, and what is still open.
- Leave out background the reader already has, alternatives nobody proposed, implementation advice nobody asked for, and recaps. Link to the source or PR instead.
- Full plain sentences. Headings only past one screen.

A skill or repo rule that sets its own format for a document (research notes, specs, Asana text) wins over this budget.

<example>
# Postgres, not MongoDB, for ticketing (2026-12-19)
We use Postgres. Seat booking changes the seat, order and payment rows together, so it needs multi-row transactions, and the team already writes SQL. MongoDB was the alternative; its transactions work but fit our relational data worse. Revisit if one Postgres primary can no longer take the write load.
</example>
