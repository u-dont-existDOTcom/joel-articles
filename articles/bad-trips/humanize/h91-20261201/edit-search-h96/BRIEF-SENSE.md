# Does each single edit still read right?

`CANDIDATES.json` lists single edits proposed for paragraphs of Joel's Substack guides; the full paragraphs are in `paragraphs.json` (id to text; each edit's `paragraph` names its paragraph). Each edit replaces `old` with `new`, once.

For every edit, read the paragraph before and after it and judge:
1. **Meaning**: does every fact, claim, step, condition, hedge and warning stay exactly as it was? (A dropped "may", a changed subject, or a lost condition is a change.)
2. **Reading**: does the edited paragraph read naturally: grammatical, no seam, no awkward repetition, nothing a careful reader would trip on?
3. **Voice**: does it still sound like the same writer (not stiffer, not more generic)?

Give each edit a verdict: `keep` (all three hold), `doubtful` (one is borderline), or `reject` (one fails), and one short line saying why, quoting the words that matter. Judge each edit on its own; don't propose other edits.

Write `SENSE.json` (edit id → {"verdict": ..., "why": ...}) and `SENSE.md` (counts of each verdict, then every edit as a row: id, old → new, verdict, why). Reply with one line of counts.

Reject any edit to **B291** or **B293** that loses or weakens an instruction, or that names a method or a means of harm,
even as an example: these two are what somebody does when talk turns to harm, and B293 is read aloud to emergency
services. Reject any edit to **B252** that changes the sequence "room → body → human → time → meaning", and any edit
inside the quotation marks of **B289**.
