---
name: cold
description: Writes a one-to-one cold email or DM to a specific person (an investor, a CEO, a mentor, a speaker, a potential partner or first customer) with the Tim Ferriss / Alex Banayan cold email template from "The Third Door", tightened with tested rules from people who send cold email at volume. Checks first for a warm intro, researches the person, writes the subject, the four short paragraphs and up to two follow-ups, and reviews the draft against a checklist before showing it. Use when the owner types /cold, or asks to "write a cold email to X", "draft an outreach email", "how do I reach out to X", "DM this person", "pitch X by email", or "follow up on my cold email". Not for bulk campaigns (list building, warm-up, deliverability): that is Sellbird.
---

# /cold: one cold email to one person

`/cold <person> [what I want]` writes a cold email the person can read in 60 seconds and answer
with one hand. It drafts only. It never sends, and it saves a Gmail draft only when the owner asks.

Sources: Alex Banayan on Colin and Samir, "The cold email template" (45:52), the template Tim
Ferriss gave him (`~/cos/Clippings/The Cold Email Expert how to get a billionaires attention..md`).
Extra rules from Instantly, "39 Things I Wish I Knew When I Started Cold Email"
(`~/cos/Clippings/39 Things I Wish I Knew When I Started Cold Email.md`), kept only where they help
a single, hand-written email.

## 0. Is cold the right door?

Cold email is the lowest rung. From best to worst:

1. An inside person introduces you in person.
2. An inside person makes a warm intro by email.
3. A handwritten letter that actually reaches them.
4. Cold email or cold DM.

Before drafting, check for an inside person: search `~/cos/05-Knowledge/People/` and
`~/cos/06-Wiki/entities/` for the person, their company and people around them (chief of staff,
assistant, co-founder, a mutual contact). The best inside person is rarely the famous one: it is
someone near them who has time. If one exists, say so in one line and offer to write the short
intro request to that person instead (or as well). Then go on with the cold email unless the owner
says otherwise.

## 1. Get the inputs

Ask only for what is missing and cannot be found (one message, at most three questions):

- **Who:** name, role, company, and the channel (email, LinkedIn, X, Instagram).
- **The ask:** what reply would count as a win.
- **Who the owner is, for them:** what makes the owner relevant to this person.

Pick the mode from the ask:

- **Advice mode** (a question, a book tip, an opinion, an intro): the template as is.
- **Business mode** (a call, a partnership, a pilot, money, their time over weeks): the same
  skeleton, with an offer and a low-pressure call ask in paragraph 3 (see below).

## 2. Research before writing (sharpen the axe)

Quality beats quantity: Banayan spent two weeks reading about the mentor before one email. Spend
real effort here, scaled to how much the reply matters:

- Read their recent work: posts, talks, interviews, podcasts, company news. Use WebSearch and
  fetch their pages; use the LinkedIn tools if the owner has them connected.
- Find **one specific thing** they made or said that the owner can reference precisely (the talk,
  the date, the point in it, what it changed). "The video you made in 2019 about X, which I've
  watched six times and which changed how I do Y" beats "I loved your recent video".
- Look for a **trigger event** that gives a reason to write now: new role, funding round, launch,
  award, a talk or a booth at an upcoming event, a post asking for something.
- Find the **overlap** with the owner: shared town, school, employer, event, mutual contact,
  something the owner built that touches their work.
- For a business ask: their problem, in their words, and one proof point the owner has that
  speaks to it.

Write only facts you read. Never invent a shared connection, a number or a quote.

## 3. Write the email: the template

Plain text. Under 120 words for the body (aim for under 100). Four short paragraphs, no more.

**Subject:** at most four words, ideally a question, human, never the offer, never bait.
Examples: `<First name>, your advice?`, `Question about <their thing>`, `<Shared thing> → quick question`.

**Paragraph 1, the opener (fixed):**

> Dear <First name>,
>
> I know you're incredibly busy and probably get a lot of messages, so this will only take 60 seconds to read.

It must then really take under 60 seconds. If the draft breaks that promise, cut it.

**Paragraph 2, who the owner is, for them (two sentences max):**
Not a résumé, not everything the owner has done. Only the one or two facts that make the owner
relevant to this person: the overlap, the specific reference from step 2, and one piece of proof
or borrowed credibility if it fits. Different for every recipient. Lead with them, not the owner.

**Paragraph 3, the ask (two sentences max):**

- *Advice mode:* one specific question they can answer on the spot, reading on their phone while
  walking to their car. Yes: "Which book would you give someone starting out in grid hardware
  sales?" No: "What advice do you have?", "Can I pick your brain?", "Will you be my mentor?"
  (asking that cold is proposing marriage at a bar; mentorship grows from small asks over years).
- *Business mode:* one sentence on what they get (an outcome in their terms, never a list of
  the owner's deliverables), then the low-pressure ask: "If this resonates, are you open to a
  15-minute call to see if there's a way we can work together?" Match the register to the
  person: a Fortune 500 CEO gets a more formal ask than a peer. Show you understand their
  problem without telling them they have it ("I know you're struggling to reach X" backfires).

One ask only. No "or I could send a case study, or we could…".

**Paragraph 4, the closer (fixed):**

> I totally understand if you're too busy to respond. Even a one or two line reply would completely make my day.
>
> All the best,
> <Owner first name>

**Signature:** name, one line of who they are, website and one handle, all as plain text, not
hyperlinked. They will look the owner up after reading; make that easy.

## 4. Review the draft before showing it

Go through every line. Fix, don't just flag.

- [ ] Body under 120 words (count them; report the count). Reads in under 60 seconds.
- [ ] Subject: four words or fewer, human, matches the email, no offer in it.
- [ ] The first line after the opener shows real attention (shows up in the inbox preview).
- [ ] Paragraph 2 is specific to this person; it would make no sense sent to anyone else.
      The personal reference is precise, not corny or over the top.
- [ ] Exactly one ask, answerable in one or two lines (advice) or with a yes/no (business).
- [ ] Business mode: outcomes for them, not what the owner does. One proof point at most.
- [ ] Plain language, no jargon, short words (aim for a 12-year-old reading level).
- [ ] No links in the body, no attachments, no PDF, Loom, Calendly or images in the first email.
- [ ] No spammy words: free, guarantee, money amounts, "limited time", "opportunity".
- [ ] Sounds like the owner, not like AI: run the `humanizer` rules over it (no "I hope this
      finds you well", no triads, no dashes everywhere, no "not X but Y").
- [ ] Nothing invented; every fact traces to a page read in step 2 or to the owner.
- [ ] Danish recipient: read the "Adapting for Danish recipients" section of
      `~/cos/04-Resources/Library/Books/The Challenger Sale.md` first. In business mode, warn the
      owner that Markedsføringsloven §10 bans unsolicited marketing email to Danish businesses
      without prior consent, and suggest the warm intro, a phone call, or a reply to something
      they posted instead. Keep the tone plain and direct, with less flattery.

## 5. Follow-ups: persistence means many doors, not one door many times

Banayan sent Tim Ferriss 32 emails and Warren Buffett's office months of letters and calls; it got
him blacklisted. Instantly caps a sequence at an opener plus two or three follow-ups in 7 to 10
days. For one hand-picked person:

- Write at most **two** follow-ups, shown with the draft:
  - Day 4 to 7: two lines, reply in the same thread, restate the one question.
  - Day 10 to 14: one new angle or a fresh trigger event, same single ask, still under 60 words.
- After that, stop writing to them. Find a different door: an inside person, an event they
  attend, good public work they might notice. Note that in the reply.
- Check the spam folder before following up (Banayan missed a yes from Mark Zuckerberg there).
- When they say yes, answer fast and confirm the details. Don't play it cool, and loop in the
  person who introduced you if there was one.

## 6. Deliver

Show, in this order:

1. One line on the door: inside person found or not.
2. Subject, email, signature, in a code block so it copies cleanly, with the word count.
3. The two follow-ups.
4. Two or three lines: the facts from research the email rests on, with links, so the owner can
   check them.

Offer once: "Save as a Gmail draft?" Only on yes, create it with the Gmail MCP tools. Never send.
If the owner wants a batch to many people, say that volume belongs in Sellbird (list, verified
addresses, warm-up, deliverability) and offer to write the angle and copy for it instead.

## Not this skill

Bulk cold email mechanics from the Instantly video stay out on purpose: email verification,
inbox warm-up, spintax, splitting big lists into many small ones, subject line A/B tests,
reply-rate tracking. They matter only at volume, where Sellbird does the work.
