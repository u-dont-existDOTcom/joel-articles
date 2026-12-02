# Does each single edit still read right?

`CANDIDATES.json` lists single edits proposed for paragraphs of Joel's Substack guides; the full paragraphs are in `paragraphs.json` (id to text; each edit's `paragraph` names its paragraph). Each candidate makes the edits listed under `edits` (each `old` replaced with its `new`, once); `text` is the paragraph after them, and `note` says what was changed.

For every edit, read the paragraph before and after it and judge:
1. **Meaning**: does every fact, claim, step, condition, hedge and warning stay exactly as it was? (A dropped "may", a changed subject, or a lost condition is a change.)
2. **Reading**: does the edited paragraph read naturally: grammatical, no seam, no awkward repetition, nothing a careful reader would trip on?
3. **Voice**: does it still sound like the same writer (not stiffer, not more generic)?

Give each edit a verdict: `keep` (all three hold), `doubtful` (one is borderline), or `reject` (one fails), and one short line saying why, quoting the words that matter. Judge each edit on its own; don't propose other edits.

Write `SENSE.json` (edit id → {"verdict": ..., "why": ...}) and `SENSE.md` (counts of each verdict, then every edit as a row: id, old → new, verdict, why). Reply with one line of counts.
